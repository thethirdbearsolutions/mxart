"""Build chamber corpus: enumerate sources -> jobs -> MIDI (one per movement) -> validate -> manifest.json
usage: build.py <chamber_dir> [only_kind]"""
import csv, glob, json, os, re, shutil, signal, sys, traceback, warnings
from fractions import Fraction
from multiprocessing import Pool
warnings.filterwarnings("ignore")
ROOT = os.path.abspath(sys.argv[1]); W = ROOT + "/_work"; S = W + "/src"
OSQ = "/home/user/openscore/stringquartets"
BORN = {"Corelli":1653,"Vivaldi":1678,"Albinoni":1671,"Telemann":1681,"Handel":1685,"J.S. Bach":1685,"Tartini":1692,"Locatelli":1695,
 "Geminiani":1687,"Leclair":1697,"Quantz":1697,"C.P.E. Bach":1714,"J.C. Bach":1735,"W.F. Bach":1710,"Stamitz":1717,"Boccherini":1743,"Haydn":1732,"Mozart":1756,
 "Saint-Georges":1745,"Pleyel":1757,"Dittersdorf":1739,"Hummel":1778,"Couperin":1668,"Gossec":1734,"Hoffmeister":1754,"Viotti":1755,"Cherubini":1760,
 "Kozeluch":1747,"D. Scarlatti":1685,"Chopin":1810,"Beethoven":1770,"Mendelssohn":1809,"Debussy":1862,"Ravel":1875,"Satie":1866,"Vaughan Williams":1872,
 "B. Marcello":1686}
CCARH = "CCARH MuseData licence (copyright CCARH, redistribution restricted; treat as copyrighted)"
jobs = []
def J(kind, src, subset, name, **m):
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("_")
    m.setdefault("year", None); m.setdefault("note", "")
    jobs.append(dict(kind=kind, src=src, subset=subset, out=f"midi/{subset}/{name}.mid", **m))

def kref(path):
    d = {}
    try:
        for l in open(path, encoding="utf-8", errors="replace"):
            if l.startswith("!!!") and ":" in l:
                k, v = l[3:].split(":", 1); d.setdefault(k.strip(), v.strip())
    except Exception: pass
    return d

# ---------- kern ----------
for f in sorted(glob.glob(S + "/musedata_humdrum-haydn-quartets/kern/*.krn")):
    r = kref(f); b = os.path.basename(f)[:-4]
    J("kern", f, "haydn_quartets", b, names=["Violin 1", "Violin 2", "Viola", "Violoncello"], composer="Haydn", work=f"{r.get('OTL','String Quartet')}, {r.get('OPS','')} {r.get('ONM','')} ({r.get('SCT','')})",
      movement=f"{r.get('OMV','')} {r.get('OMD','')}".strip(), genre="quartet", instrumentation="string quartet",
      source="https://github.com/musedata/humdrum-haydn-quartets", source_format="kern", licence=CCARH)
for f in sorted(glob.glob(S + "/musedata_humdrum-mozart-quartets/kern/*.krn")):
    r = kref(f); b = os.path.basename(f)[:-4]
    J("kern", f, "mozart_quartets", b, names=["Violin 1", "Violin 2", "Viola", "Violoncello"], composer="Mozart", work=f"{r.get('OTL','String Quartet')} {r.get('SCT', b.split('-')[0])}",
      movement=f"{r.get('OMV','')} {r.get('OMD','')}".strip(), genre="quartet", instrumentation="string quartet",
      source="https://github.com/musedata/humdrum-mozart-quartets", source_format="kern", licence=CCARH)
for op, g, sub, ins, yr in (("op5","solo_sonata","corelli_violin_sonatas_op5","violin, bc",1700),
                            ("op6","concerto_grosso","corelli_concerti_grossi_op6","concertino 2 vn+vc, ripieno strings, bc",1714)):
    for f in sorted(glob.glob(f"{S}/musedata_humdrum-corelli/{op}/*.krn")):
        r = kref(f); b = os.path.basename(f)[:-4]
        J("kern", f, sub, b, composer="Corelli", work=f"{ {'trio_sonata':'Trio sonata','solo_sonata':'Violin sonata','concerto_grosso':'Concerto grosso'}[g]} {r.get('ONM', b)}",
          movement=r.get("OMV", ""), genre=g, instrumentation=ins, year=yr, source="https://github.com/musedata/humdrum-corelli", source_format="kern", licence=CCARH,
          note="pitch+duration only; opp. 1/3/4 overlap with DCMLab Corelli already in mxbench/human" if g == "trio_sonata" else "pitch+duration only")
for op, g, ins, yr in (("op01","trio_sonata","2 violins, bc",1705),("op02","solo_sonata","violin, bc",1709)):
    for f in sorted(glob.glob(f"{S}/musedata_vivaldi/{op}/kern/*.krn")):
        r = kref(f); b = os.path.basename(f)[:-4]
        J("kern", f, "vivaldi_sonatas", b, composer="Vivaldi", work=f"Sonata op. {r.get('OPS','')} no. {r.get('ONM','')} ({r.get('SCT','')})",
          movement=f"{r.get('OMV','')} {r.get('OMD','')}".strip(), genre=g, instrumentation=ins, year=yr, source="https://github.com/musedata/vivaldi", source_format="kern", licence=CCARH)
for f in sorted(glob.glob(S + "/craigsapp_beethoven-string-quartets/kern/*.krn")):
    r = kref(f); b = os.path.basename(f)[:-4]
    J("kern", f, "negative_beethoven_quartets", b, names=["Violin 1", "Violin 2", "Viola", "Violoncello"], composer="Beethoven", work=f"{r.get('OTL','String Quartet')} {r.get('OPS','')} {r.get('ONM','')}".strip(),
      movement=f"{r.get('OMV','')} {r.get('OMD','')}".strip(), genre="quartet", instrumentation="string quartet",
      source="https://github.com/craigsapp/beethoven-string-quartets", source_format="kern", licence=CCARH, note="NEGATIVE example (Beethoven)")
for f in sorted(glob.glob(S + "/craigsapp_bach-musical-offering/kern/*.krn")):
    r = kref(f); b = os.path.basename(f)[:-4]
    J("kern", f, "bach_chamber", b, composer="J.S. Bach", work="Musical Offering BWV 1079", movement=r.get("OTL", b), genre="other_chamber", instrumentation="mixed (ricercars, canons, trio sonata)",
      year=1747, source="https://github.com/craigsapp/bach-musical-offering", source_format="kern", licence="unclear (no licence file; craigsapp kern)")
for rep, comp, sub, cap in (("craigsapp_mozart-piano-sonatas","Mozart","solo_keyboard",36),("craigsapp_haydn-piano-sonatas","Haydn","solo_keyboard",25),
                            ("craigsapp_chopin-preludes","Chopin","chopin",99),("craigsapp_chopin-mazurkas","Chopin","chopin",99)):
    for f in sorted(glob.glob(f"{S}/{rep}/kern/*.krn"))[:cap]:
        r = kref(f); b = os.path.basename(f)[:-4]
        J("kern", f, sub, f"{comp.lower()}_{b}", composer=comp, work=f"{r.get('OTL', b)} {r.get('OPS','')} {r.get('ONM','')} {r.get('SCT','')}".strip(),
          movement=f"{r.get('OMV','')} {r.get('OMD','')}".strip(), genre="solo_keyboard", instrumentation="piano",
          source=f"https://github.com/{rep.replace('_','/',1)}", source_format="kern", licence="unclear (kernScores / craigsapp repository; see repo LICENSE/README)")

# ---------- MuseData stage2 / stage1 ----------
def md_dirs(base, stage="stage2"):
    out = []
    for d, sub, files in os.walk(base):
        if f"/{stage}/" in d + "/" and not sub and files and "/outputs/" not in d and "/.git/" not in d and d.rstrip("/").split("/")[-1] != stage:
            if any(re.fullmatch(r"\d\d", x) for x in files): out.append(d)
    return sorted(out)
def md_head(d):
    try:
        f = sorted(x for x in os.listdir(d) if re.fullmatch(r"\d\d", x))[0]
        L = open(f"{d}/{f}", encoding="latin-1").read().split("\n")[:12]
        return L[5].strip() if len(L) > 5 else "", L[6].strip() if len(L) > 6 else "", L[4].strip() if len(L) > 4 else ""
    except Exception: return "", "", ""
def md(base, subset, composer, genre, ins, src, label, year=None, stage="stage2", skip=None, note=""):
    for d in md_dirs(base, stage):
        rel = os.path.relpath(d, base)
        if skip and re.search(skip, rel): continue
        wt, mt, wk = md_head(d)
        parts = [p for p in rel.split("/") if p != stage]
        J("musedata", d, subset, f"{label}_{'_'.join(parts)}", composer=composer, work=f"{label} {parts[0] if len(parts)>1 else ''} {wt}".strip(), movement=f"{parts[-1]} {mt}".strip(),
          genre=genre, instrumentation=ins, year=year, source=src + "/" + os.path.relpath(d, S).split("/",1)[1], source_format="musedata-" + stage, licence=CCARH, note=note)
BV = "https://bitbucket.org/musedata/vivaldi/src/master"; V = S + "/bb_vivaldi"
md(V+"/lecene/op3", "vivaldi_concerti", "Vivaldi", "concerto_grosso", "1-4 solo violins (+vc), strings, bc", BV, "vivaldi_op3", 1711, note="L'estro armonico: concerti for 1, 2 and 4 violins; labelled concerto_grosso as a group")
md(V+"/roger/op4", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin, strings, bc", BV, "vivaldi_op4", 1716)
md(V+"/lecene/op8", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin, strings, bc", BV, "vivaldi_op8", 1725)
md(V+"/lecene/op09", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin, strings, bc", BV, "vivaldi_op9", 1727)
md(V+"/lecene/op10", "vivaldi_concerti", "Vivaldi", "solo_concerto", "flute, strings, bc", BV, "vivaldi_op10", 1729)
md(V+"/lecene/op11", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin/oboe, strings, bc", BV, "vivaldi_op11", 1729)
md(V+"/lecene/op12", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin, strings, bc", BV, "vivaldi_op12", 1729)
md(V+"/micro/op7", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin/oboe, strings, bc", BV, "vivaldi_op7", 1720)
md(V+"/micro/op8", "vivaldi_concerti", "Vivaldi", "solo_concerto", "violin, strings, bc", BV, "vivaldi_op8micro", 1725)
md(V+"/micro/misc", "vivaldi_concerti", "Vivaldi", "solo_concerto", "flautino/recorder, strings, bc", BV, "vivaldi_misc", None, skip=r"\.old")
md(V+"/op5", "vivaldi_sonatas", "Vivaldi", "solo_sonata", "violin(s), bc", BV, "vivaldi_op5", 1716, note="op. 5: nos 1-4 violin sonatas, 5-6 trio sonatas")
BB = "https://bitbucket.org/musedata/bach/src/master"; B = S + "/bb_bach/bg/orch"
for d in sorted(glob.glob(B + "/1*")):
    n = os.path.basename(d); num = int(n[:4])
    if num >= 1066: continue          # orchestral suites: not chamber/concerto, skipped
    g = "concerto_grosso" if 1046 <= num <= 1051 else "solo_concerto"
    md(d, "bach_concerti", "J.S. Bach", g, "Brandenburg concerto ensemble" if g == "concerto_grosso" else "solo violin(s), strings, bc", BB, f"bwv{n}", 1721 if g == "concerto_grosso" else None,
       note="transposing instruments (horns/trumpet) may be at written pitch" if num in (1046, 1047) else "")
BH = "https://bitbucket.org/musedata/handel/src/master"; H = S + "/bb_handel"
md(H+"/chry/orch/op02", "handel_trio_sonatas", "Handel", "trio_sonata", "2 treble instruments, bc", BH, "handel_op2", 1733)
md(H+"/chry/orch/op05", "handel_trio_sonatas", "Handel", "trio_sonata", "2 violins, bc", BH, "handel_op5", 1739)
md(H+"/chry/orch/op03", "handel_concerti_grossi", "Handel", "concerto_grosso", "oboes, bassoons, strings, bc", BH, "handel_op3", 1734)
md(H+"/chry/orch/hwv334", "handel_concerti_grossi", "Handel", "concerto_grosso", "2 wind choirs, strings (Concerto a due cori no. 2?)", BH, "handel_hwv334")
md(H+"/brit/orch/op06", "handel_concerti_grossi", "Handel", "concerto_grosso", "concertino 2 vn+vc, ripieno strings, bc", BH, "handel_op6", 1739, stage="stage1",
   note="from MuseData stage1 (pitch+duration only, no part names)")
for d in sorted(glob.glob(H + "/chry/orch/hwv*")):
    n = os.path.basename(d)
    if n == "hwv334": continue
    md(d, "handel_concerti_misc", "Handel", "solo_concerto", "see part names", BH, f"handel_{n}", None, stage="stage2")
    if not md_dirs(d, "stage2"):
        md(d, "handel_concerti_misc", "Handel", "solo_concerto", "unknown (stage1, no part names)", BH, f"handel_{n}", None, stage="stage1", note="from MuseData stage1; genre guessed (HWV 287-318 are concertos; HWV 380-385 are trio sonatas)")
for j in jobs:
    m = re.search(r"handel_hwv(38\d)", j["out"])
    if m: j["genre"] = "trio_sonata"; j["subset"] = "handel_trio_sonatas"; j["out"] = j["out"].replace("handel_concerti_misc", "handel_trio_sonatas")
BM = "https://bitbucket.org/musedata/mozart/src/master"; M = S + "/bb_mozart"
md(M+"/bhl/conc", "mozart_concerti", "Mozart", "solo_concerto", "solo (piano; K.622 clarinet), orchestra", BM, "mozart", note="transposing winds may be at written pitch")
md(M+"/nma/conc", "mozart_concerti", "Mozart", "solo_concerto", "piano, orchestra", BM, "mozart_nma", note="transposing winds may be at written pitch")
md(M+"/bhl/duos", "mozart_chamber", "Mozart", "other_chamber", "violin+viola duos (K.423/424); 2 horns (K.487)", BM, "mozart")

# ---------- OpenScore string quartets (mxl, one score per movement) ----------
comps = {r["id"]: r for r in csv.DictReader(open(OSQ + "/data/composers.tsv", encoding="utf-8"), delimiter="\t")}
sets = {r["id"]: r for r in csv.DictReader(open(OSQ + "/data/sets.tsv", encoding="utf-8"), delimiter="\t")}
MAIN = {"Boccherini","Dittersdorf","Gossec","Haydn","Hoffmeister","Mozart","Saint-Georges","Viotti","Cherubini"}
MODERN = {"Debussy","Ravel","Koechlin","Cras","Delius","Bridge","Moeran","Janáček","Bartók","Berg","Schulhoff","Müller-Hermann","Zemlinsky"}
negcount = {}
for r in csv.DictReader(open(OSQ + "/data/scores.tsv", encoding="utf-8"), delimiter="\t"):
    f = f"{OSQ}/scores/{r['path']}/sq{r['id']}.mxl"
    if not os.path.exists(f): continue
    st = sets.get(r["set_id"], {}); c = comps.get(st.get("composer_id"), {})
    sur = r["path"].split(",")[0]
    born = int(c["born"]) if c.get("born", "").isdigit() else None
    if sur in ("Haydn", "Mozart", "Beethoven"): continue   # already covered by kern editions (and Haydn by mxbench/human); skipped to save time
    if sur in MAIN: sub, note = "openscore_quartets_classical", ("duplicates repertoire in haydn_quartets/mozart_quartets (different edition)" if sur in ("Haydn","Mozart") else "")
    elif sur in MODERN: sub, note = "modern_quartets", ""
    elif sur == "Beethoven": sub, note = "negative_beethoven_quartets", "NEGATIVE example (Beethoven); may duplicate kern edition"
    else:
        negcount[sur] = negcount.get(sur, 0) + 1
        if negcount[sur] > 4: continue        # moderate amount only
        sub, note = "negative_romantic_quartets", "NEGATIVE example (post-Beethoven Romantic)"
    if sur == "Cherubini": note = "born 1760 (pre-Beethoven generation) but quartets date from 1814-37"
    J("mxl", f, sub, f"{sur}_{st.get('name','') }_{r['id']}"[:90], composer=c.get("name", sur), composer_born=born, work=st.get("name", ""), movement=r["name"], genre="quartet",
      instrumentation="string quartet", source="https://github.com/OpenScore/StringQuartets " + r["link"], source_format="mxl", licence="CC0 1.0", note=note)

# ---------- DCMLab note TSVs ----------
DL = "CC BY-NC-SA 4.0"
def dcml(rep, subset, composer, genre, ins, names, cap=999, note=""):
    meta = {}
    mp = f"{S}/DCMLab_{rep}/metadata.tsv"
    if os.path.exists(mp):
        for r in csv.DictReader(open(mp, encoding="utf-8"), delimiter="\t"):
            meta[r.get("piece") or r.get("fname") or ""] = r
    fs = sorted(glob.glob(f"{S}/DCMLab_{rep}/notes/*.notes.tsv"))
    if cap < len(fs): fs = fs[:: max(1, len(fs) // cap)][:cap]
    for f in fs:
        b = os.path.basename(f).replace(".notes.tsv", ""); r = meta.get(b, {})
        yr = r.get("composed_end") or r.get("composed_start") or ""
        J("dcml", f, subset, f"{rep}_{b}", composer=composer, work=(r.get("workTitle") or r.get("title_text") or b), movement=(r.get("movementTitle") or r.get("movementNumber") or b),
          genre=genre, instrumentation=ins, names=names, year=int(yr) if yr.isdigit() else None, source=f"https://github.com/DCMLab/{rep}", source_format="dcml-tsv (from MuseScore)", licence=DL, note=note)
Q4 = ["Violin 1", "Violin 2", "Viola", "Violoncello"]; KB = ["right hand", "left hand"]
dcml("pleyel_quartets", "pleyel_quartets", "Pleyel", "quartet", "string quartet", Q4)
dcml("couperin_concerts", "couperin_concerts", "Couperin", "other_chamber", "treble instrument(s), bc (Concerts royaux / Les goûts-réunis)", None)
dcml("bach_solo", "bach_chamber", "J.S. Bach", "solo_sonata", "unaccompanied violin / cello / flute", None)
dcml("mendelssohn_quartets", "negative_romantic_quartets", "Mendelssohn", "quartet", "string quartet", Q4, cap=16, note="NEGATIVE example (post-Beethoven Romantic)")
for rep, comp, cap in (("jc_bach_sonatas","J.C. Bach",30),("wf_bach_sonatas","W.F. Bach",30),("cpe_bach_keyboard","C.P.E. Bach",30),("handel_keyboard","Handel",20),
                       ("kozeluh_sonatas","Kozeluch",20),("couperin_clavecin","Couperin",20),("scarlatti_sonatas","D. Scarlatti",30),("bach_en_fr_suites","J.S. Bach",30)):
    dcml(rep, "solo_keyboard", comp, "solo_keyboard", "keyboard", KB, cap=cap)
dcml("debussy_suite_bergamasque", "modern_piano", "Debussy", "solo_keyboard", "piano", KB)
dcml("ravel_piano", "modern_piano", "Ravel", "solo_keyboard", "piano", KB)

# ---------- Mutopia (already-built MIDI) ----------
mi = W + "/mutopia/index.json"
if os.path.exists(mi):
    DROP = re.compile(r"Kunst der Fuge|Contrapunctus|Wohltemperierte|Mass\b|Aria|\bAir\b|Symphon|Ouverture|Overture|Serenade|Masonic|Salvum|Passacaglia|Menuet in G|transposed|Sinfoni|Arioso|Siciliano$|hymn|Pastorale|Deum|Regina|Domine|Dialogus|Alles was ihr|from Atalanta|from Deidamia|Artifice|Firework|Cantat|Magnificat|Psalm|Motet|Requiem|Kyrie|Zauberfl|Messiah|Oper|Lied|Song|Chor|Ave |Laudate|Wassermusik|Water Music|Minuet in G|March", re.I)
    PARTW = re.compile(r"(^|[-_])(cello|violoncello|viol[ai]n?o?|violin|viola|bass|basso|continuo|flute|flauto|oboe|corno|horn|fagotto|bassoon|clarinet|piano|harpsichord|cembalo|mandolin[oe]?|part|v[12]|vc|va|alto|trumpet|tromba|harp)([-_ ]?(one|two|i+|[0-9a-z]))*([-_]\d+)?$", re.I)
    def mfilter(r):
        fs = r["files"]
        if DROP.search(r["title"]): return []
        if r["group"] == "main" and re.search(r"guitar|trombone|trumpet duet|recorder trio|lute", r["instrument"], re.I) and r["dir"] == "BachJS": return []
        st = lambda f: os.path.basename(f)[:-4]
        sc = [f for f in fs if re.search(r"score|conductor|director|full|partitur", st(f), re.I)]
        if sc: fs = sc
        elif len(fs) > 1:
            fs = [f for f in fs if not PARTW.search(st(f))]      # per-part MIDIs: drop
        numbered = {re.sub(r"[-_]\d+$", "", st(f)) for f in fs if re.search(r"[-_]\d+$", st(f))}
        fs = [f for f in fs if not (st(f) in numbered)]           # drop whole-work file when per-movement files exist
        return fs
    for r in json.load(open(mi)):
        for f in mfilter(r):
            ins = re.sub(r"^for ", "", r["instrument"]); t = (r["title"] + " " + ins).lower()
            n = len(re.findall(r",| and |&", ins)) + 1
            t = (r["title"] + " " + (r["opus"] or "") + " " + ins).lower()
            if r["solo_keyboard"]: g = "solo_keyboard"
            elif "concerto grosso" in t or "concerti grossi" in t or "brandenburg" in t: g = "concerto_grosso"
            elif "concert" in r["title"].lower() or re.search(r"estro armonico|op\. 8, no", t): g = "solo_concerto"
            elif "quintet" in t: g = "quintet"
            elif "quartet" in t or "kleine nachtmusik" in t: g = "quartet"
            elif re.search(r"\btrio\b|terzetto", t): g = "trio_sonata" if r["style"] == "Baroque" else "other_chamber"
            elif re.search(r"\bdue\b|\bduo\b|duet|\btwo\b|\bdeux\b|\b2 |four violins|canons", t): g = "other_chamber"
            elif re.search(r"sonat|partita|suite|fantasi|bwv 100\d|bwv 101[0-3]", t) or n == 1 and re.fullmatch(r"(violine?|cello|flute|oboe|recorder)", ins.lower()): g = "solo_sonata"
            else: g = "other_chamber"
            comp = re.sub(r"^by ", "", r["by"]); born = re.search(r"\((\d{4})", comp)
            sub = {"main": "mutopia_baroque_classical", "modern": "modern_mutopia", "chopin": "chopin"}[r["group"]]
            yr = re.search(r"\b(1[5-9]\d\d)\b", r["date"] or "")
            J("mid", f, sub, f"{r['dir']}_{r['id']}_{os.path.basename(f)[:-4]}", composer=re.sub(r"\s*\(.*", "", comp), composer_born=int(born.group(1)) if born else None,
              work=(r["title"] + (" " + r["opus"] if r["opus"] else "")).strip(), movement=os.path.basename(f)[:-4], genre=g, instrumentation=ins, year=int(yr.group(1)) if yr else None,
              source=r["mid_url"], source_format="ly-midi", licence=r["licence"] or "unclear", note="genre guessed from title/instrument; a multi-movement piece may be one file" )

# ---------- PDMX (MuseScore.com public-domain uploads; MIDI shipped in the dataset) ----------
ps = W + "/pdmx/sel.json"
if os.path.exists(ps):
    for r in json.load(open(ps)):
        if not r.get("file"): continue
        c = r["composer"]; modern = c in ("Vaughan Williams", "Ravel", "Debussy", "Satie")
        sub = ("modern_vaughan_williams" if c == "Vaughan Williams" else "modern_pdmx") if modern else "pdmx_rare_composers"
        lic = {"cc-zero": "CC0 1.0 (as declared by MuseScore uploader)", "publicdomain": "Public Domain Mark (as declared by MuseScore uploader)"}.get(r["license"], r["license"])
        if r["license_conflict"] == "True": lic += "; PDMX flags a licence conflict -> unclear"
        if c == "Vaughan Williams": lic = "copyrighted in life+70 countries (composer d. 1958; PD in US/Canada only); uploader declared " + r["license"]
        if c == "Ravel": lic += "; composer d. 1937, PD in life+70 countries since 2008"
        J("mid", r["file"], sub, f"{c}_{r['i']:04d}_{r['title'][:50]}", composer=c, work=r["title"], movement="", genre=r["genre"], instrumentation=f"{r['n_tracks']} track(s), see MIDI",
          source="https://zenodo.org/records/15571083 (PDMX mid.tar.gz: " + r["mid"] + ")", source_format="mid (MuseScore export)", licence=lic,
          note="user transcription from MuseScore.com via PDMX; unverified edition, may be an arrangement or contain several movements; genre assigned by hand from title" + ("; " + r["extra_note"] if r.get("extra_note") else ""))

# ---------- tobis-notenarchiv.de: J.S. Bach chamber music (capella-exported MIDI, whole works) ----------
ti = W + "/tobis/index.json"
if os.path.exists(ti):
    for r in json.load(open(ti)):
        b = os.path.basename(r["file"])
        if not re.fullmatch(r"BWV_\d{4}\.mid", b): continue      # skip part-only (_Vl, _Fl, _VdG) and variant files
        n = int(b[4:8]); dub = {1020: "attrib. doubtful (C.P.E. Bach?)", 1022: "doubtful", 1024: "doubtful (Pisendel?)", 1025: "after S.L. Weiss", 1031: "attrib. doubtful", 1033: "attrib. doubtful", 1036: "doubtful (C.P.E. Bach?)", 1037: "by J.G. Goldberg", 1038: "attrib. doubtful", 1040: "canonic trio from BWV 208"}.get(n, "")
        J("mid", r["file"], "bach_chamber", f"tobis_{b[:-4]}", composer="J.S. Bach", work=f"BWV {n}", movement="(whole work)", genre="trio_sonata" if 1036 <= n <= 1040 else r["genre"],
          instrumentation=r["instrumentation"] if not 1021 <= n <= 1026 else "violin, bc", source=r["url"], source_format="mid (capella export)", licence="CC BY-NC-SA 4.0",
          note="; ".join(x for x in ("whole multi-movement work in ONE file, not split per movement", dub) if x))

# ================= conversion =================
def md_score_files(d):
    """MuseData dirs can hold extra 'sound'-only files (doublings, written-out dynamics) next to the real parts.
    music21 reads the numerically named files; return those that belong to the 'parts' or 'score' group, or None if no filtering is needed."""
    mem = {}
    for f in sorted(os.listdir(d)):
        if not re.fullmatch(r"\d\d", f): continue
        try: head = open(f"{d}/{f}", encoding="latin-1").read(1500)
        except Exception: continue
        m = re.search(r"Group memberships:(.*)", head)
        mem[f] = m.group(1).split() if m else None
    keep = [f for f, v in mem.items() if v and ("parts" in v or "score" in v)]
    return None if not keep or len(keep) == len(mem) else keep
CANON = [(r"J\. ?S\. Bach", "J.S. Bach"), (r"W\. ?A\. Mozart|Wolfgang", "Mozart"), (r"F\. ?J\. Haydn|Joseph Haydn", "Haydn"), (r"Telemann", "Telemann"), (r"Handel|Händel", "Handel"),
         (r"Vivaldi", "Vivaldi"), (r"Corelli", "Corelli"), (r"Quantz", "Quantz"), (r"Boccherini", "Boccherini"), (r"Saint-Georges", "Saint-Georges"), (r"Dittersdorf", "Dittersdorf"),
         (r"Satie", "Satie"), (r"Debussy", "Debussy"), (r"Ravel", "Ravel"), (r"Couperin", "Couperin"), (r"C\. ?P\. ?E\. Bach", "C.P.E. Bach"), (r"B\. Marcello", "B. Marcello")]
def canon(c):
    for pat, name in CANON:
        if re.search(pat, c): return name
    return c
class TO(Exception): pass
def _alarm(*a): raise TO()
def write_midi(tracks, path, tsigs, pad=0.0):
    """tracks: list of (name, [(on_ql, dur_ql, midi)]); tsigs: [(ql, num, den)]"""
    import mido
    mf = mido.MidiFile(type=1, ticks_per_beat=480); t0 = mido.MidiTrack(); mf.tracks.append(t0)
    last = 0; seen = set()
    t0.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(100), time=0))
    for ql, num, den in sorted(tsigs):
        tick = round((ql + (pad if ql > 0 else 0)) * 480)
        if tick in seen or den not in (1, 2, 4, 8, 16, 32): continue
        seen.add(tick); t0.append(mido.MetaMessage("time_signature", numerator=num, denominator=den, time=tick - last)); last = tick
    total = 0; ch = 0
    for name, notes in tracks:
        if not notes: continue
        ev = []
        for on, dur, p in notes:
            if dur <= 0 or not (0 <= p <= 127): continue
            s = round((on + pad) * 480); e = max(s + 1, round((on + pad + dur) * 480))
            ev += [(s, 1, "note_on", p), (e, 0, "note_off", p)]; total += 1
        tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("track_name", name=str(name)[:60], time=0))
        c = ch % 15; c = c + 1 if c >= 9 else c; ch += 1; last = 0
        for tick, _, kind, p in sorted(ev):
            tr.append(mido.Message(kind, note=p, velocity=80 if kind == "note_on" else 0, channel=c, time=tick - last)); last = tick
    if total == 0: raise ValueError("no notes")
    os.makedirs(os.path.dirname(path), exist_ok=True); mf.save(path)
    return total, len(mf.tracks) - 1
def from_m21(j, path):
    from music21 import converter, meter, stream
    k = {"format": "musedata"} if j["kind"] == "musedata" else {"format": "humdrum"} if j["kind"] == "kern" else {}
    src = j["src"]
    if j["kind"] == "musedata":
        keep = md_score_files(src)
        if keep is not None:
            import tempfile
            tmp = tempfile.mkdtemp(prefix="md_", dir=W)
            for f in keep: shutil.copyfile(f"{src}/{f}", f"{tmp}/{f}")
            src = tmp
    sc = converter.parse(src, **k)
    if src != j["src"]: shutil.rmtree(src, ignore_errors=True)
    parts = list(sc.parts) or [sc]
    pad = 0.0; ts = []
    try:
        ms = parts[0].getElementsByClass(stream.Measure)
        if ms: pad = float(ms[0].paddingLeft or 0)
        for t in parts[0].recurse().getElementsByClass(meter.TimeSignature):
            ts.append((float(t.getOffsetInHierarchy(parts[0])), t.numerator, t.denominator))
    except Exception: pass
    tracks = []
    for i, p in enumerate(parts):
        nm = p.partName
        if not nm or re.fullmatch(r"\d{6,}", str(nm)):
            try: nm = p.getInstrument(returnDefault=False).instrumentName
            except Exception: nm = None
        if not nm and j.get("names") and len(parts) == len(j["names"]): nm = j["names"][i]
        nm = nm or f"part {i+1}"
        try: fl = p.stripTies().flatten()
        except Exception: fl = p.flatten()
        ns = []
        for n in fl.notes:
            d = float(n.duration.quarterLength)
            if d <= 0: continue
            for pt in getattr(n, "pitches", ()): ns.append((float(n.offset), d, pt.midi))
        tracks.append((nm, ns))
    return write_midi(tracks, path, ts, pad)
def F(x):
    try: return Fraction(x) if x not in ("", None) else None
    except Exception:
        try: return Fraction(float(x)).limit_denominator(960)
        except Exception: return None
def from_dcml(j, path):
    rows = list(csv.DictReader(open(j["src"], encoding="utf-8"), delimiter="\t"))
    col = "quarterbeats_all_endings" if rows and rows[0].get("quarterbeats_all_endings") not in (None,) and any(r.get("quarterbeats_all_endings") for r in rows) else "quarterbeats"
    pad = Fraction(0); ts = []; lastts = None; staves = {}
    first = [r for r in rows if r.get("mc") == "1"]
    if first and first[0].get("mn") == "0":
        mo = [F(r.get("mn_onset")) for r in first]; mo = [m for m in mo if m is not None]
        if mo: pad = min(mo) * 4
    for r in rows:
        on = F(r.get(col)); d = F(r.get("duration_qb"))
        if on is None or d is None: continue
        if r.get("timesig") and r["timesig"] != lastts and "/" in r["timesig"]:
            lastts = r["timesig"]; a, b = lastts.split("/"); ts.append((float(on), int(a), int(b)))
        if r.get("gracenote") or d <= 0: continue
        staves.setdefault(int(float(r.get("staff") or 1)), []).append((on, d, int(float(r["midi"])), r.get("tied", "")))
    tracks = []
    for s in sorted(staves):
        open_ = {}; out = []
        for on, d, p, tied in sorted(staves[s]):
            if tied in ("0", "-1", "0.0", "-1.0") and p in open_ and abs(out[open_[p]][0] + out[open_[p]][1] - on) < Fraction(1, 64):
                o = out[open_[p]]; out[open_[p]] = (o[0], o[1] + d, p)
            else:
                out.append((on, d, p)); open_[p] = len(out) - 1
        nm = j.get("names")[s - 1] if j.get("names") and s - 1 < len(j["names"]) else f"staff {s}"
        tracks.append((nm, [(float(a), float(b), c) for a, b, c in out]))
    if ts: ts[0] = (0.0, ts[0][1], ts[0][2])
    return write_midi(tracks, path, ts, float(pad))
def work(j):
    sys.path.insert(0, "/home/user/mxart-repo")
    out = f"{ROOT}/{j['out']}"; res = {"ok": False, "loads": False, "err": ""}
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(240)
    try:
        if j["kind"] == "mid":
            os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copyfile(j["src"], out)
            import mido; mf = mido.MidiFile(out)
            res["notes"] = sum(1 for t in mf.tracks for m in t if m.type == "note_on" and m.velocity > 0); res["tracks"] = sum(1 for t in mf.tracks if any(m.type == "note_on" for m in t))
        elif j["kind"] == "dcml": res["notes"], res["tracks"] = from_dcml(j, out)
        else: res["notes"], res["tracks"] = from_m21(j, out)
        res["ok"] = True
        if res["notes"] < 20: res["err"] = "very short"
    except TO: res["err"] = "timeout"
    except Exception as e: res["err"] = f"{type(e).__name__}: {str(e)[:150]}"
    signal.alarm(0)
    if res["ok"]:
        signal.alarm(120)
        try:
            import mxart; res["loads"] = bool(mxart.load_any(out))
        except TO: res["verr"] = "validate timeout"
        except BaseException as e: res["verr"] = f"{type(e).__name__}: {str(e)[:120]}"
        signal.alarm(0)
    return j["out"], res

if __name__ == "__main__":
    seen = set(); uj = []
    for j in jobs:
        if j["out"] in seen: continue
        seen.add(j["out"]); uj.append(j)
    jobs = uj
    only = sys.argv[2] if len(sys.argv) > 2 else None
    cache_p = W + "/results.json"; cache = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
    todo = [j for j in jobs if (not only or j["kind"] == only) and not (j["out"] in cache and cache[j["out"]]["ok"] and os.path.exists(f"{ROOT}/{j['out']}"))]
    PRI = {"mid": 0, "dcml": 1, "musedata": 2, "kern": 3, "mxl": 4}
    def pri(j):
        k, sub = j["kind"], j["subset"]
        if k in ("mid", "dcml", "musedata"): return PRI[k]
        if k == "kern": return 3 if sub not in ("solo_keyboard", "chopin", "negative_beethoven_quartets") else 4 if sub == "negative_beethoven_quartets" else 6 if sub == "chopin" else 7
        return 5 if not sub.startswith("negative") else 8
    todo.sort(key=pri)
    print("jobs", len(jobs), "todo", len(todo), flush=True)
    if "--list" in sys.argv:
        import collections; print(collections.Counter(j["subset"] for j in jobs)); sys.exit()
    with Pool(int(os.environ.get('JOBS', '4')), maxtasksperchild=40) as pool:
        for i, (o, r) in enumerate(pool.imap_unordered(work, todo, chunksize=1)):
            cache[o] = r
            if not r["ok"] or not r["loads"]: print("PROBLEM", o, r, flush=True)
            if i % 25 == 0:
                print(i, flush=True); json.dump(cache, open(cache_p, "w"))
    json.dump(cache, open(cache_p, "w"))
    man = []; failed = []
    for j in jobs:
        r = cache.get(j["out"])
        if not r:
            failed.append({"src": os.path.relpath(j["src"], W) if j["src"].startswith(W) else j["src"], "subset": j["subset"], "error": "not attempted (run stopped at time box)"}); continue
        if not r["ok"]:
            failed.append({"src": os.path.relpath(j["src"], W) if j["src"].startswith(W) else j["src"], "subset": j["subset"], "error": r["err"]}); continue
        c = canon(j["composer"]); born = BORN.get(c) or j.get("composer_born")
        note = "; ".join(x for x in (j["note"], r.get("err", ""), r.get("verr", "")) if x)
        man.append({"file": j["out"], "subset": j["subset"], "composer": c, "composer_born": born, "title": f"{j['work']} - {j['movement']}".strip(" -"), "work": j["work"], "movement": j["movement"],
                    "year": j["year"], "genre": j["genre"], "instrumentation": j["instrumentation"], "source": j["source"], "source_format": j["source_format"],
                    "licence": j["licence"], "loads": r["loads"], "tracks": r.get("tracks"), "notes": r.get("notes"), "note": note})
    json.dump(man, open(ROOT + "/manifest.json", "w"), indent=1, ensure_ascii=False)
    json.dump(failed, open(W + "/failed_conversions.json", "w"), indent=1, ensure_ascii=False)
    keep = {m["file"] for m in man}
    for d, _, fs in os.walk(ROOT + "/midi"):
        for f in fs:
            if os.path.relpath(os.path.join(d, f), ROOT) not in keep: os.remove(os.path.join(d, f))
    print("manifest", len(man), "failed", len(failed), "not loading", sum(not m["loads"] for m in man))
