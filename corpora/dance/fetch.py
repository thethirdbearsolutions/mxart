#!/usr/bin/env python3
"""Rebuild the `dance` corpus (courtly/social dances c.1500-1750) from scratch.

    python3 fetch.py            # download (cached in _work/) + convert + validate + manifest.json

Sources
  1. DCMLab corpora on GitHub (bach_en_fr_suites, bach_solo, couperin_concerts, couperin_clavecin):
     MuseScore .mscx is not readable by music21, so MIDI is built from the repos' own `notes/*.tsv`
     note lists (quantised score positions), one track per staff.
  2. Mutopia Project: listing pages for Style=Baroque/Renaissance, LilyPond-built .mid per piece
     (or the per-movement *-mids.zip).
  3. Playford's Dancing Master in ABC (John Chambers' collection on trillian.mit.edu), via music21.
  4. Sarge Gerbode's lute editions (browse.lutemusic.org), MIDI exported from Fronimo tablature.
Polite: <= 2 requests/second per host, generic User-Agent.
"""
import csv, glob, html, io, json, os, re, subprocess, sys, time, urllib.request, zipfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "_work")
MIDI = os.path.join(HERE, "midi")
UA = {"User-Agent": "corpus-fetch/1.0"}
_last = {}


def get(url, dest, pause=0.5):
    """Cached, rate-limited download. Returns dest or None."""
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    host = url.split("/")[2]
    wait = _last.get(host, 0) + pause - time.time()
    if wait > 0:
        time.sleep(wait)
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
    except Exception as e:  # noqa
        print("FAIL", url, e, flush=True)
        _last[host] = time.time()
        return None
    _last[host] = time.time()
    with open(dest, "wb") as f:
        f.write(data)
    return dest


# ---------------------------------------------------------------- dance-type normalisation
DANCES = [
    ("other:basse_danse", r"bass[ea] ?dan[scz]e?|bassadan[sz]a|basse danse"),
    ("other:pavaniglia", r"pavanigl"),
    ("other:padoana", r"padoana"),
    ("pavane", r"pava[nm]|pavin|pavyn|paduan|padovan"),
    ("galliard", r"gall?[iy]ard|gaillard|gagliard|gallyard"),
    ("allemande", r"al+emand|almain|almayn|\balman\b|almand|allmand|alemana|almaigne|\balmande"),
    ("courante", r"cou?r+ant|corrente|\bcorent"),
    ("sarabande", r"sar+aband|zarabanda"),
    ("gigue", r"gigue|gique|\bgiga\b|\bjigg?e?s?\b"),
    ("minuet", r"menuet|minuet"),
    ("gavotte", r"gavot"),
    ("bourree", r"bour+[eé]+|bouree|\bborea\b|\bboree\b"),
    ("branle", r"bran[sl]+e|\bbrawl|\bbrando\b"),
    ("chaconne", r"chacon|ciac+on"),
    ("other:passacaglia", r"passacag|passacail"),
    ("country_dance", r"country dan|contredan"),
    ("other:passepied", r"passepied"),
    ("other:volta", r"\bvolt[ea]s?\b|lavolta"),
    ("other:passamezzo", r"pass[ae]mez|pass ?e ?mez|passo e mez|passomez"),
    ("other:saltarello", r"saltarel"),
    ("other:tordion", r"tou?rdion"),
    ("other:rigaudon", r"rigaudon|rigadoon"),
    ("other:forlane", r"forlan"),
    ("other:loure", r"\bloure"),
    ("other:musette", r"muset"),
    ("other:tambourin", r"tambourin"),
    ("other:polonaise", r"polonaise|polonoise"),
    ("other:siciliana", r"sicilian|sicilien"),
    ("other:hornpipe", r"hornpipe"),
    ("other:canarie", r"\bcanar"),
    ("other:ballet", r"\bball?ett?[oi]?\b|\bbalet\b"),
    ("other:spagnoletta", r"spagnolet"),
    ("other:piva", r"\bpiva\b"),
    ("other:calata", r"\bcalata"),
    ("other:bergamasca", r"bergamas"),
    ("other:moresca", r"moresc"),
    ("other:ronde", r"\bronde\b"),
    ("other:nachtanz", r"nachtan"),
    ("other:tanz", r"\btan[tz]+\b|\bdantz"),
    ("other:anglaise", r"anglaise"),
]
DANCES = [(g, re.compile(p, re.I)) for g, p in DANCES]


def classify(text):
    """Return (genre, all_genres_found) by earliest match in text, or (None, [])."""
    t = re.sub(r"[_\-]+", " ", text)
    t = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", t)
    hits = []
    for g, rx in DANCES:
        m = rx.search(t)
        if m:
            hits.append((m.start(), g))
    hits.sort()
    return (hits[0][1], [g for _, g in hits]) if hits else (None, [])


def slug(s):
    s = re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
    return s[:90] or "x"


MANIFEST = []


def add(path, subset, composer, title, year, genre, instr, source, fmt, licence, note=""):
    MANIFEST.append(dict(file=os.path.relpath(path, HERE), subset=subset, composer=composer, title=title,
                         year=year, genre=genre, instrumentation=instr, source=source,
                         source_format=fmt, licence=licence, note=note))


# ---------------------------------------------------------------- 1. DCMLab notes.tsv -> MIDI
def tsv_to_midi(tsv, out, staff_names, title):
    import mido
    TPQ = 480
    rows = list(csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t"))
    notes = []  # [staff, onset(Fraction), dur(Fraction), midi]
    openties = {}
    tsigs = []
    for r in rows:
        q = r.get("quarterbeats_all_endings") or r.get("quarterbeats")
        if not q or not r.get("midi"):
            continue
        on = Fraction(q)
        dur = Fraction(r["duration_qb"]).limit_denominator(960)
        if r.get("gracenote") or dur == 0:
            continue
        st = int(r["staff"]); p = int(r["midi"]); tied = r.get("tied", "")
        ts = r.get("timesig")
        if ts and (not tsigs or tsigs[-1][1] != ts):
            tsigs.append((on - Fraction(r["mc_onset"]) * 4, ts))
        key = (st, p)
        if tied in ("0", "-1") and key in openties and openties[key][1] + openties[key][2] == on:
            n = openties[key]; n[2] += dur
            if tied == "-1":
                del openties[key]
            continue
        n = [st, on, dur, p]
        notes.append(n)
        if tied in ("1", "0"):
            openties[key] = n
    if not notes:
        return False
    mf = mido.MidiFile(ticks_per_beat=TPQ)
    meta = mido.MidiTrack(); mf.tracks.append(meta)
    meta.append(mido.MetaMessage("track_name", name=title, time=0))
    meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(96), time=0))
    t0 = 0
    for on, ts in tsigs:
        try:
            a, b = ts.split("/"); tick = max(0, int(on * TPQ))
            meta.append(mido.MetaMessage("time_signature", numerator=int(a), denominator=int(b), time=tick - t0))
            t0 = tick
        except Exception:
            pass
    for ch, st in enumerate(sorted({n[0] for n in notes})):
        tr = mido.MidiTrack(); mf.tracks.append(tr)
        tr.append(mido.MetaMessage("track_name", name=staff_names.get(st, f"staff {st}"), time=0))
        ev = []
        for s, on, dur, p in notes:
            if s == st:
                ev.append((int(on * TPQ), 1, p)); ev.append((int((on + dur) * TPQ), 0, p))
        ev.sort()
        t = 0
        for tick, kind, p in ev:
            tr.append(mido.Message("note_on" if kind else "note_off", note=p, velocity=72 if kind else 0,
                                   channel=ch % 16, time=tick - t))
            t = tick
    os.makedirs(os.path.dirname(out), exist_ok=True)
    mf.save(out)
    return True


def do_dcmlab():
    src = os.path.join(WORK, "src")
    os.makedirs(src, exist_ok=True)
    for repo in ["bach_en_fr_suites", "bach_solo", "couperin_concerts", "couperin_clavecin"]:
        d = os.path.join(src, "dcmlab_" + repo)
        if not os.path.isdir(d):
            subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/DCMLab/{repo}", d], check=False)
        if not os.path.isdir(d):
            print("FAIL clone", repo); continue
        meta = {r["piece"]: r for r in csv.DictReader(open(os.path.join(d, "metadata.tsv"), encoding="utf-8"), delimiter="\t")}
        stems = sorted(os.path.basename(f)[:-len(".notes.tsv")] for f in glob.glob(os.path.join(d, "notes", "*.notes.tsv")))
        prev = None; chosen = []
        for stem in stems:
            wm = re.match(r"(BWV\d+|c\d+|\d+)", stem)
            work = wm.group(1) if wm else stem.split("_")[0]
            g, allg = classify(re.sub(r"^(BWV\d+_\d+[a-z]?_|c\d+n\d+_|\d+_)", "", stem))
            note = ""
            if g is None and re.search(r"double|trio", stem, re.I) and prev and prev[0] == work:
                g = prev[1]; note = f"'{stem.split('_')[-1]}' attached to the preceding {g} ({prev[2]}); "
            if g is None:
                prev = None if not re.search(r"double", stem, re.I) else prev
                continue
            if not re.search(r"double|trio", stem, re.I):
                prev = (work, g, stem)
            chosen.append((stem, work, g, note))
        names = {c[0] for c in chosen}
        for stem, work, g, note in chosen:
            m = meta.get(stem, {})
            staffs = {}
            for i in range(1, 9):
                if m.get(f"staff_{i}_instrument"):
                    staffs[i] = m[f"staff_{i}_instrument"]
            out = os.path.join(MIDI, "dcmlab_" + repo, stem.encode("ascii", "ignore").decode() + ".mid")
            if not tsv_to_midi(os.path.join(d, "notes", stem + ".notes.tsv"), out, staffs, stem):
                print("FAIL tsv", stem); continue
            # pairs: Menuet I / II etc.
            for a, b in (("_II", "_I"), ("_I", "_II"), ("II", "I"), ("I", "II"), ("_2", "_1"), ("_1", "_2")):
                if stem.endswith(a):
                    partner = stem[: -len(a)] + b
                    cands = [n for n in names if n != stem and re.sub(r"_\d+[a-z]?_", "_", n) == re.sub(r"_\d+[a-z]?_", "_", partner)]
                    if cands:
                        note += f"paired with {cands[0]}; "
                    break
            yr = m.get("composed_end") or m.get("composed_start") or ""
            comp = {"bach": "Johann Sebastian Bach", "coup": "François Couperin"}[repo[:4]]
            title = " ".join(x for x in [m.get("workTitle", ""), m.get("movementTitle", "")] if x) or stem
            if stem not in title:
                title = f"{title} [{stem}]"
            add(out, "dcmlab_" + repo, comp, title, int(yr) if yr.isdigit() else None, g,
                ", ".join(staffs.values()) or "keyboard", f"https://github.com/DCMLab/{repo}", "dcml-notes-tsv",
                "CC BY-NC-SA 4.0",
                note + "MIDI built from DCML notes.tsv (MuseScore-derived note list); repeats not unfolded, all volta endings in sequence, ornaments/grace notes omitted, fixed tempo 96")


# ---------------------------------------------------------------- 2. Mutopia
def mutopia_parse(h):
    out = []
    for t in re.findall(r'<table class="table-bordered result-table">(.*?)</table>', h, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).replace("\xa0", " ").strip()
                 for c in re.findall(r"<td>(.*?)</td>", t, re.S)]
        m = re.search(r"piece-info\.cgi\?id=(\d+)", t)
        mid = re.search(r'href="([^"]+\.mid)"', t)
        zp = re.search(r'href="([^"]+-mids\.zip)"', t)
        lic = re.search(r'legal\.html#\w+">([^<]+)<', t)
        if m:
            out.append(dict(id=m.group(1), title=cells[0], composer=re.sub(r"^by ", "", cells[1]), opus=cells[2],
                            instr=re.sub(r"^for ", "", cells[4]), date=cells[5], style=cells[6],
                            licence=lic.group(1) if lic else "unclear",
                            mid=mid.group(1) if mid else None, zip=zp.group(1) if zp else None))
    return out


# zips whose members are only numbered: movement identified by position in the zip + time signature (checked by hand)
MUTOPIA_NUMBERED = {
    "474": {"12title-hub": "allemande", "13title-hub": "courante", "14title-hub": "sarabande", "15title-hub": "minuet", "16title-hub": "gigue"},   # BWV 825
    "602": {"22title-hub": "allemande"},                                                                                                    # BWV 826 (only 2 movements on Mutopia)
    "1080": {"BWV-827-1": "allemande", "BWV-827-2": "courante", "BWV-827-3": "sarabande", "BWV-827-6": "gigue"},                             # BWV 827
    "2114": {"4-Partita-1": "allemande", "4-Partita-2": "courante", "4-Partita-4": "sarabande", "4-Partita-5": "minuet", "4-Partita-6": "gigue"},  # BWV 828
    "421": {"52title-hub": "allemande", "53title-hub": "courante", "54title-hub": "sarabande", "55title-hub": "minuet", "56title-hub": "other:passepied", "57title-hub": "gigue"},  # BWV 829
    "1497": {"BWV-830-1": "allemande", "BWV-830-2": "courante"},                                                                              # BWV 830 (later movements ambiguous)
    "353": {"Suite7": "allemande", "Suite7-1": "gigue", "Suite7-2": "courante", "Suite7-3": "sarabande"},                                    # Froberger, order A-G-C-S assumed
}
MUTOPIA_ZIP_EXTRA = re.compile(r"suite|partita|ballet|balet|pièces de clavecin|sonat", re.I)
MUTOPIA_SKIP_INSTR = re.compile(r"^(Guitar|String Quartet|Trombone Quartet|Flute and Guitar|Eb Alto Saxophone|Accordion|Violin, Viola)$|^Transcribed", re.I)


def do_mutopia(dcml_keys):
    pieces = {}
    for style in ["Renaissance", "Baroque"]:
        start = 0
        while True:
            fn = get(f"https://www.mutopiaproject.org/cgibin/make-table.cgi?startat={start}&Style={style}",
                     os.path.join(WORK, "mutopia", f"{style}_{start:05d}.html"))
            if not fn:
                break
            h = open(fn, encoding="utf-8", errors="replace").read()
            for p in mutopia_parse(h):
                pieces[p["id"]] = p
            if f"startat={start + 10}&" not in h:
                break
            start += 10
    for p in sorted(pieces.values(), key=lambda x: int(x["id"])):
        g, allg = classify(p["title"])
        is_suite = bool(MUTOPIA_ZIP_EXTRA.search(p["title"])) and p["zip"]
        if g is None and not is_suite:
            continue
        comp = re.sub(r"\s*\(.*", "", p["composer"])
        death = re.search(r"[–-]\s*c?\.?\s*(\d{4})\)", p["composer"])
        if death and int(death.group(1)) > 1790:      # later composers filed under Baroque (Sor, Devienne ...)
            continue
        if re.search(r"transpos|saxophone|pour violons ou altos|\baria\b", p["title"], re.I):
            continue
        if "Bach" in comp and MUTOPIA_SKIP_INSTR.search(p["instr"]):
            continue                                   # modern arrangements of Bach
        bwv = re.search(r"BWV\s*(?:Anh\.?\s*)?(\d+[a-z]?)", p["opus"] + " " + p["title"] + " " + (p["mid"] or p["zip"] or ""))
        bwv = bwv.group(1) if bwv else None
        yr = re.search(r"\d{4}", p["date"]); yr = int(yr.group(0)) if yr else None
        url = p["mid"] or p["zip"]
        base = f"mutopia{p['id']}_{slug(comp.split()[-1])}"
        items = []  # (member_name, bytes, genre, allg)
        dest = get(url, os.path.join(WORK, "mutopia_dl", p["id"] + "_" + os.path.basename(url)))
        if not dest:
            continue
        if p["mid"]:
            items.append(("", open(dest, "rb").read(), g, allg))
        else:
            try:
                z = zipfile.ZipFile(dest)
            except Exception as e:
                print("FAIL zip", url, e); continue
            members = [n for n in z.namelist() if n.lower().endswith((".mid", ".midi"))]
            zbase = os.path.basename(url)[:-len("-mids.zip")]
            stems = {os.path.splitext(os.path.basename(n))[0] for n in members}
            whole_only = g is not None and zbase in stems and all(re.fullmatch(re.escape(zbase) + r"(-\d+)?", x) for x in stems)
            for n in sorted(members):
                stem_n = os.path.splitext(os.path.basename(n))[0]
                if p["id"] in MUTOPIA_NUMBERED:
                    if stem_n in MUTOPIA_NUMBERED[p["id"]]:
                        mg = MUTOPIA_NUMBERED[p["id"]][stem_n]
                        items.append((stem_n + "_" + mg.split(":")[-1], z.read(n), mg, [mg, "NUMBERED"]))
                    continue
                if whole_only:           # the title is the dance; numbered members are sections/variations of it
                    if stem_n == zbase:
                        items.append(("", z.read(n), g, allg))
                    continue
                mg, mall = classify(stem_n)
                if mg is None and g is not None and len(members) == 1:
                    mg, mall = g, allg
                if mg is None:
                    continue
                items.append((os.path.splitext(os.path.basename(n))[0], z.read(n), mg, mall))
            if not items and members:
                print(f"NOTE mutopia {p['id']} '{p['title']}': {len(members)} zip members, none named after a dance: {members[:6]}")
        for member, data, mg, mall in items:
            if mg == "other:ballet" and p["zip"]:
                continue                               # 'ballet' here is the stage work's title, not a movement's dance type
            if bwv and (bwv, mg) in dcml_keys:
                continue                               # same Bach movement already taken from DCMLab
            out = os.path.join(MIDI, "mutopia", base + ("_" + slug(member) if member else "") + ".mid")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "wb").write(data)
            note = ""
            if "NUMBERED" in mall:
                note = "movement identified from its position in the zip and its time signature, not from a title; "
            elif len(mall) > 1:
                note = "title names several dances: " + ", ".join(mall) + "; "
            title = p["title"] + (f" / {member}" if member else "") + (f" ({p['opus']})" if p["opus"] else "")
            add(out, "mutopia", comp, title, yr, mg, p["instr"], url, "ly-midi", p["licence"],
                note + f"Mutopia piece id {p['id']}; LilyPond-built MIDI")


# ---------------------------------------------------------------- 3. Playford (ABC)
def do_playford():
    from music21 import converter
    base = "https://trillian.mit.edu/~jc/music/book/Playford/"
    idx = get(base, os.path.join(WORK, "playford", "index.html"))
    if not idx:
        return
    names = sorted(set(re.findall(r'href="([^"/]*PLFD[0-9]+_[0-9]+\.abc)"', open(idx, encoding="utf-8", errors="replace").read())))
    for n in names:
        f = get(base + n, os.path.join(WORK, "playford", "abc", n))
        if not f:
            continue
        txt = open(f, encoding="utf-8", errors="replace").read()
        m = re.search(r"PLFD(\d{4})_(\d+)", n)
        t = re.search(r"^T:\s*(.+)$", txt, re.M)
        title = t.group(1).strip() if t else n
        out = os.path.join(MIDI, "playford_dancing_master", f"plfd{m.group(2)}_{m.group(1)}_{slug(n.split('_PLFD')[0])}.mid")
        extra = ""
        os.makedirs(os.path.dirname(out), exist_ok=True)

        def conv(text):
            s = converter.parseData(text, format="abc")
            if hasattr(s, "scores") and len(s.scores):
                s = s.scores[0]
            if not len(s.flatten().notes):
                raise ValueError("no notes parsed")
            s.write("midi", fp=out)
        try:
            conv(txt)
        except Exception as e:
            # music21 cannot expand some repeat structures: retry with repeat signs and endings flattened
            lines = []
            for ln in txt.splitlines():
                if not re.match(r"^[A-Za-z]:", ln):
                    ln = re.sub(r"\[[12]|\|[12]", "|", ln)
                    ln = ln.replace("::", "|").replace(":|", "|").replace("|:", "|")
                lines.append(ln)
            try:
                conv("\n".join(lines))
                extra = "; music21 could not expand the repeats (" + type(e).__name__ + "), converted with repeats flattened"
            except Exception as e2:
                print("FAIL abc", n, repr(e2)[:100]); continue
        g2, _ = classify(title)
        add(out, "playford_dancing_master", "trad. (pub. John Playford)", title, int(m.group(1)), "country_dance",
            "melody (unspecified treble instrument, violin)", base + n, "abc", "unclear",
            f"Dancing Master tune no. {int(m.group(2))} (Keller/Barlow numbering), year = edition of first appearance; "
            "ABC transcription from John Chambers' collection, no licence statement (tunes public domain); monophonic"
            + (f"; title names a {g2} but it is printed as a country dance" if g2 and g2 != "country_dance" else "") + extra)


# ---------------------------------------------------------------- 4. Gerbode lute editions
LUTE_DIRS = [  # (path, subset, composer, year, label)
    ("sources/DalzaJ/intabulatura_v4_1508", "gerbode_dalza_1508", "Joan Ambrosio Dalza", 1508, "Dalza, Intabolatura de lauto libro quarto (Petrucci 1508)"),
    ("sources/AttaingnantP/dixhuit_basses_danses_1530", "gerbode_attaingnant_1530", "anon. (pub. Pierre Attaingnant)", 1530, "Attaingnant, Dixhuit basses dances (1530)"),
    ("sources/LeRoy/fantaisies_et_danses_1568", "gerbode_leroy_1568", "Adrian Le Roy", 1568, "Le Roy, fantaisies et danses (1568)"),
    ("sources/AdriaenssenE/pratum_musicum_1584", "gerbode_adriaenssen_1584", "Emanuel Adriaenssen (arr.)", 1584, "Adriaenssen, Pratum musicum (1584)"),
    ("sources/BarleyW/A_New_Booke_of_Tabliture_for_the_Lute_1596", "gerbode_barley_1596", "various (pub. William Barley)", 1596, "Barley, A New Booke of Tabliture (1596)"),
    ("sources/Molinaro_1599", "gerbode_molinaro_1599", "Simone Molinaro", 1599, "Molinaro, Intavolatura di liuto libro primo (1599)"),
    ("sources/Robinson_schoole_of_musicke_1603", "gerbode_robinson_1603", "Thomas Robinson", 1603, "Robinson, The Schoole of Musicke (1603)"),
    ("sources/Negri_nuove_inventione_1604", "gerbode_negri_1604", "Cesare Negri", 1604, "Negri, Nuove inventioni di balli (1604)"),
    ("sources/DowlandR/Varietie_of_Lute_Lessons_1610", "gerbode_varietie_1610", "various (ed. Robert Dowland)", 1610, "R. Dowland, Varietie of Lute-Lessons (1610)"),
    ("sources/BallardR/Premier_Livre_de_Tablature_de_Luth_1611", "gerbode_ballard_1611", "Robert Ballard", 1611, "Ballard, Premier livre de tablature de luth (1611)"),
    ("sources/BallardR/Diverses_Pieces_mises_sur_le_luth_1614", "gerbode_ballard_1614", "Robert Ballard", 1614, "Ballard, Diverses pieces mises sur le luth (1614)"),
]
LUTE_COMPOSERS = {  # dir: (name, approx year or None)
    "Dowland": ("John Dowland", 1600), "Holborne": ("Anthony Holborne", 1599), "Byrd": ("William Byrd", 1600),
    "Susato": ("Tielman Susato", 1551), "Gervaise": ("Claude Gervaise", 1550), "RJohnson": ("Robert Johnson", 1615),
    "Allison": ("Richard Allison", 1600), "Robinson": ("Thomas Robinson", 1603), "Froberger": ("Johann Jacob Froberger", 1650),
    "Lully": ("Jean-Baptiste Lully", 1675), "Rameau": ("Jean-Philippe Rameau", 1730), "Handel": ("George Frideric Handel", 1720),
    "Visee": ("Robert de Visée", 1686), "VGaultier": ("Ennemond 'Vieux' Gaultier", 1640), "Reusner": ("Esaias Reusner", 1670),
    "Losy": ("Jan Antonín Losy", 1700), "Caroso": ("Fabritio Caroso", 1581), "Mace": ("Thomas Mace", 1676),
    "Simpson": ("Thomas Simpson", 1617), "Vallet": ("Nicolas Vallet", 1615), "Borrono": ("Pietro Paolo Borrono", 1546),
    "Gorzanis": ("Giacomo Gorzanis", 1565), "Morlaye": ("Guillaume Morlaye", 1552), "Weiss": ("Silvius Leopold Weiss", 1725),
    "Sweelinck": ("Jan Pieterszoon Sweelinck", 1610), "Terzi": ("Giovanni Antonio Terzi", 1593), "Barbetta": ("Giulio Cesare Barbetta", 1582),
    "Garsi": ("Santino Garsi da Parma", 1600), "Mercure": ("John Mercure", 1640), "GallotJ": ("Jacques Gallot", 1670),
    "Marais": ("Marin Marais", 1700), "Sanz": ("Gaspar Sanz", 1674), "Roncalli": ("Ludovico Roncalli", 1692),
    "Cabezon": ("Antonio de Cabezón", 1557), "Ortiz": ("Diego Ortiz", 1553), "Kargel": ("Sixt Kargel", 1574),
    "Bakfark": ("Bálint Bakfark", 1553), "Forqueray": ("Antoine Forqueray", 1720), "Pilkington": ("Francis Pilkington", 1605),
    "Van_eyck": ("Jacob van Eyck", 1649), "Huet": ("Gregorio Huet", 1600), "Reys": ("Jakub Reys", 1600),
    "Coleman": ("Charles Coleman", 1650), "Kellner": ("David Kellner", 1747), "Coprario": ("John Coprario", 1610),
    "Anon": ("anon.", None), "Popular": ("trad.", None),
}
VARIANT = re.compile(r"(_(P|T|BT|B|GM|FM|AM|DM|CM|EM|\d+C|\d+c|G|A|D|bandora|orpharion|theorbo|archlute|keyboard|duet|v\d))+$")
DANCE_WORDS = re.compile(r"pava\w*|pavin\w*|gall?[iy]ard\w*|gaillarde?s?|gagliard\w*|\d+|^the$|^a$|^to$|^of$|^s$", re.I)


def do_lute():
    root = "https://browse.lutemusic.org/"
    dirs = LUTE_DIRS + [("composers/" + k, None, v[0], v[1], "composer folder " + k) for k, v in LUTE_COMPOSERS.items()]
    small = []
    for path, subset, composer, year, label in dirs:
        lst = get(root + path + "/midi/", os.path.join(WORK, "lute", path.replace("/", "__") + ".midi.html"))
        if not lst:
            continue
        files = sorted(set(re.findall(r'href="([^"/?]+\.mid)"', open(lst, encoding="utf-8", errors="replace").read())))
        # one variant per piece: prefer the un-suffixed base edition
        groups = {}
        for f in files:
            stem = urllib.request.unquote(f)[:-4]
            groups.setdefault(VARIANT.sub("", stem), []).append(f)
        sel = []
        for basekey, fs in sorted(groups.items()):
            g, allg = classify(basekey)
            if g is None and "lachrim" in basekey.lower():
                g, allg = "pavane", ["pavane"]          # Dowland's Lachrimae pavan, filed without the word
            if g is None:
                continue
            fs.sort(key=lambda x: (len(x), x))
            sel.append((basekey, fs[0], g, allg, len(fs)))
        # pavan/galliard pairs sharing a name within the same folder
        def key(b):
            return " ".join(w for w in re.split(r"[_\W]+", b) if w and not DANCE_WORDS.fullmatch(w)).lower()
        pav = {key(b): b for b, _, g, _, _ in sel if g == "pavane" and key(b)}
        gal = {key(b): b for b, _, g, _, _ in sel if g == "galliard" and key(b)}
        sub = subset or ("gerbode_" + path.split("/")[-1].lower() if len(sel) >= 10 else "gerbode_misc_composers")
        for basekey, f, g, allg, nvar in sel:
            src = root + path + "/midi/" + f
            dl = get(src, os.path.join(WORK, "lute_dl", path.replace("/", "__"), urllib.request.unquote(f)))
            if not dl:
                continue
            out = os.path.join(MIDI, sub, slug(path.split("/")[-1].split("_")[0] + "_" + basekey) + ".mid")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "wb").write(open(dl, "rb").read())
            note = f"from {label}; MIDI exported from Sarge Gerbode's Fronimo lute-tablature edition (score-derived, not a performance)"
            if nvar > 1:
                note += f"; {nvar} variant encodings on the site, one kept"
            if len(allg) > 1:
                note += "; title names several dances: " + ", ".join(allg)
            k = key(basekey)
            if g == "pavane" and k in gal:
                note += f"; paired galliard: {gal[k]}"
            if g == "galliard" and k in pav:
                note += f"; paired pavan: {pav[k]}"
            if year and path.startswith("composers/"):
                note += "; year approximate (composer's active period)"
            add(out, sub, composer, basekey.replace("_", " "), year, g, "lute (or related plucked instrument)", src, "mid",
                "unclear", note)


# ---------------------------------------------------------------- validation + manifest
def validate():
    sys.path.insert(0, "/home/user/mxart-repo")
    try:
        import mxart
    except Exception as e:
        print("mxart not importable:", e); mxart = None
    for m in MANIFEST:
        ok = False
        if mxart:
            try:
                ok = bool(mxart.load_any(os.path.join(HERE, m["file"])))
            except Exception as e:
                m["note"] = (m["note"] + "; " if m["note"] else "") + "mxart error: " + repr(e)[:80]
        m["loads"] = ok


def main():
    do_dcmlab()
    dcml_keys = set()
    for m in MANIFEST:
        b = re.search(r"BWV(\d+)", m["file"])
        if b:
            dcml_keys.add((b.group(1), m["genre"]))
    do_mutopia(dcml_keys)
    do_playford()
    do_lute()
    validate()
    json.dump(MANIFEST, open(os.path.join(HERE, "manifest.json"), "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(MANIFEST), "files")
    print(Counter(m["subset"] for m in MANIFEST))
    print(Counter(m["genre"] for m in MANIFEST))
    print("loads false:", sum(1 for m in MANIFEST if not m["loads"]))


if __name__ == "__main__":
    main()
