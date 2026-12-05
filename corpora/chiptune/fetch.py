#!/usr/bin/env python3
"""Rebuild the `chiptune` corpus from scratch.

  python3 fetch.py            # everything
  python3 fetch.py --no-fan   # NES-MDB only (skip the VGMusic fan transcriptions)

Sources
  1. NES-MDB (github.com/chrisdonahue/nesmdb), MIDI format + composer metadata, hosted on Google Drive.
     MIDI extracted from the actual 2A03 register logs (VGM), tracks p1 / p2 / tr / no.
  2. VGMusic.com fan-sequenced MIDI (last resort) for SNES Final Fantasy IV-VI, Game Boy, C64.

Scratch goes to _work/. Output: midi/<subset>/*.mid and manifest.json.
"""
import hashlib, io, json, os, pickle, re, shutil, signal, sys, tarfile, time, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "_work")
MIDI = os.path.join(HERE, "midi")
UA = "Mozilla/5.0 (generic research client)"
LIC = "copyrighted; research use only"

DRIVE = "https://drive.google.com/uc?export=download&id="
NES_MIDI = ("nesmdb_midi.tar.gz", "1w2uo1Cmio4gz6nGUhZOtzF54kPkoKyo7",
            "37610e2ca5fe70359c85170cf1f4982596783bb304c59d9c439f68c24ff4ee93")
NES_META = ("nesmdb_composers.pkl", "1tHkC4WV0-jCtVhg3Ql1cSvuWM3iBjk_T",
            "a327a34e64e9809c5cdceed882d5519d99e5cdc9c206a096ccd74975c694af62")

# NES-MDB games put in the `uematsu` subset: (year, display title, note)
UEMATSU_NES = {
    "117_FinalFantasy": (1987, "Final Fantasy", ""),
    "118_FinalFantasyII": (1988, "Final Fantasy II (Famicom)",
                           "game-level credit also lists J. Strauss II and Tchaikovsky: a few tracks are arrangements"),
    "119_FinalFantasyIII": (1990, "Final Fantasy III (Famicom)",
                            "game-level credit also lists Beethoven and 'Unknown': a few tracks are arrangements"),
    "190_King_sKnight": (1986, "King's Knight", "not Final Fantasy; sole composer credit Uematsu"),
    "275_RadRacer": (1987, "Rad Racer", "not Final Fantasy; sole composer credit Uematsu"),
    "011_Aliens_Alien2": (1987, "Aliens: Alien 2 (FDS)", "not Final Fantasy; sole composer credit Uematsu"),
}

VG = "https://www.vgmusic.com/music/"
# (page, subset, platform, {game header: (composer, year, display game)} or None for "sample every game", per-game cap)
FAN_PAGES = [
    ("console/nintendo/snes/", "uematsu", "SNES", {
        "Final Fantasy II": ("Nobuo Uematsu", 1991, "Final Fantasy IV (US: Final Fantasy II)"),
        "Final Fantasy V (Japan)": ("Nobuo Uematsu", 1992, "Final Fantasy V"),
        "Final Fantasy III": ("Nobuo Uematsu", 1994, "Final Fantasy VI (US: Final Fantasy III)"),
    }, None),
    ("console/nintendo/gameboy/", "uematsu", "Game Boy", {
        "Final Fantasy Legend": ("Nobuo Uematsu", 1989, "The Final Fantasy Legend (Makai Toushi SaGa)"),
        "Final Fantasy Legend II": ("Nobuo Uematsu; Kenji Ito", 1990, "Final Fantasy Legend II (SaGa 2)"),
    }, None),
    ("console/nintendo/gameboy/", "gameboy_fan", "Game Boy", None, 2),
    ("computer/commodore/commodore/", "c64_fan", "Commodore 64", None, None),
]


def get(url, dest, tries=3):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return True
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(dest, "wb") as f:
                f.write(data)
            return True
        except Exception as e:  # noqa
            err = e
            time.sleep(2 + 2 * i)
    print("FAILED", url, err, file=sys.stderr)
    return False


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):  # metadata is only dict/list/str
        raise pickle.UnpicklingError("global %s.%s forbidden" % (module, name))


def uncamel(s):
    s = s.replace("_", " ")
    s = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", s)
    s = re.sub(r"(?<=[A-Za-z])(?=[0-9])", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def build_nes(entries):
    dl = os.path.join(WORK, "dl")
    os.makedirs(dl, exist_ok=True)
    for name, gid, digest in (NES_MIDI, NES_META):
        p = os.path.join(dl, name)
        if not get(DRIVE + gid, p):
            raise SystemExit("NES-MDB download blocked: " + name)
        if sha(p) != digest:
            raise SystemExit("checksum mismatch for " + name + " (Google Drive interstitial page?)")
    with open(os.path.join(dl, NES_META[0]), "rb") as f:
        meta = SafeUnpickler(f, encoding="latin1").load()
    keys = sorted(meta, key=len, reverse=True)
    for sub in ("nes", "uematsu"):
        os.makedirs(os.path.join(MIDI, sub), exist_ok=True)
    seen = set()
    with tarfile.open(os.path.join(dl, NES_MIDI[0])) as tf:
        for m in tf:
            if not (m.isfile() and m.name.endswith(".mid")):
                continue
            split, base = m.name.split("/")[-2:]
            base = os.path.basename(base)
            stem = base[:-4]
            game = next((k for k in keys if stem.startswith(k + "_")), None)
            rest = stem[len(game) + 1:] if game else stem
            mm = re.match(r"(\d+)_(\d+)(.*)$", rest)
            trackno = int(mm.group(2)) if mm else None
            ttitle = uncamel(mm.group(3)) if mm else rest
            comps = meta.get(game, {}).get("composers", []) if game else []
            u = UEMATSU_NES.get(game)
            sub = "uematsu" if u else "nes"
            assert base not in seen, base
            seen.add(base)
            rel = "midi/%s/%s" % (sub, base)
            with open(os.path.join(HERE, rel), "wb") as out:
                shutil.copyfileobj(tf.extractfile(m), out)
            gname = u[1] if u else uncamel(game.split("_", 1)[1]) if game else "?"
            note = ("chip extraction (NES-MDB, from VGM register log): expressive/unquantised timing, "
                    "22050 ticks per beat at fixed 120 bpm = 44100 ticks/s, no real tempo or bar grid; "
                    "velocity = chip volume 0-15, CC11/CC12 = volume/timbre changes; "
                    "track 'no' note numbers 1-16 are noise-period indices, not pitches; DPCM channel omitted; "
                    "composer credit is per game, not per track; titles de-camel-cased from file names")
            if u and u[2]:
                note += "; " + u[2]
            entries.append({
                "file": rel, "subset": sub, "composer": "; ".join(comps) if comps else "unknown",
                "title": "%s: %s" % (gname, ttitle), "year": u[0] if u else None,
                "genre": "video game music (chiptune)",
                "instrumentation": "NES 2A03: pulse 1, pulse 2, triangle, noise",
                "source": "https://github.com/chrisdonahue/nesmdb (nesmdb_midi.tar.gz, Google Drive id %s)" % NES_MIDI[1],
                "source_format": "mid (extracted from VGM chip log)",
                "licence": LIC, "note": note,
                "platform": "NES/Famicom", "game": gname, "game_id": game, "track": ttitle,
                "track_no": trackno, "extraction": "chip", "nesmdb_split": split,
                "vgm_pack": meta.get(game, {}).get("download_url") if game else None,
            })


def parse_listing(html):
    """-> [(game, href, title, sequencer)]"""
    out = []
    parts = re.split(r'<td class="header" colspan="5">', html)
    for p in parts[1:]:
        game = re.sub(r"<[^>]+>", "", p.split("</td>")[0]).strip()
        for row in re.split(r"<tr>", p)[1:]:
            m = re.search(r'<td><a href="([^"]+\.mid)">(.*?)</a>', row, re.S)
            if not m:
                continue
            tds = re.findall(r"<td[^>]*>(.*?)(?=<td|</tr>|$)", row, re.S)
            seq = re.sub(r"<[^>]+>", "", tds[2]).strip() if len(tds) > 2 else ""
            out.append((game, m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip(), seq))
    return out


def unent(s):
    import html
    return html.unescape(s)


def build_fan(entries):
    cache = os.path.join(WORK, "vgmusic")
    os.makedirs(cache, exist_ok=True)
    taken = set()
    for page, sub, platform, games, cap in FAN_PAGES:
        tag = page.strip("/").split("/")[-1]
        lp = os.path.join(cache, tag + ".html")
        if not get(VG + page, lp):
            print("listing blocked", page, file=sys.stderr)
            continue
        rows = parse_listing(open(lp, encoding="utf-8", errors="replace").read())
        os.makedirs(os.path.join(MIDI, sub), exist_ok=True)
        os.makedirs(os.path.join(cache, tag), exist_ok=True)
        count = {}
        for game, href, title, seq in rows:
            game_u = unent(game)
            if games is not None and game_u not in games:
                continue
            if (page, href) in taken:
                continue
            count[game] = count.get(game, 0) + 1
            if cap and count[game] > cap:
                continue
            taken.add((page, href))
            safe = re.sub(r"[^A-Za-z0-9._-]", "_", urllib.parse.unquote(href))
            cp = os.path.join(cache, tag, safe)
            if not os.path.exists(cp):
                ok = get(VG + page + urllib.parse.quote(urllib.parse.unquote(href)), cp)
                time.sleep(0.55)
                if not ok:
                    continue
            prefix = {"SNES": "snes", "Game Boy": "gb", "Commodore 64": "c64"}[platform]
            rel = "midi/%s/%s_%s" % (sub, prefix, safe)
            shutil.copyfile(cp, os.path.join(HERE, rel))
            comp, year, gname = games[game_u] if games else ("unknown (not given by source)", None, game_u)
            entries.append({
                "file": rel, "subset": sub, "composer": comp, "title": "%s: %s" % (gname, unent(title)),
                "year": year, "genre": "video game music (fan MIDI transcription)",
                "instrumentation": "General MIDI arrangement by ear of %s music (channels are the sequencer's, not the chip's)" % platform,
                "source": VG + page + href, "source_format": "mid",
                "licence": "copyrighted/fan transcription",
                "note": "FAN TRANSCRIPTION, not chip data; sequenced by '%s'; may be performance-style or embellished; "
                        "composer credit assigned by collector from general knowledge of the game, not from the source"
                        % unent(seq) if games else
                        "FAN TRANSCRIPTION, not chip data; sequenced by '%s'; composer not given by source" % unent(seq),
                "platform": platform, "game": gname, "game_id": game_u, "track": unent(title),
                "track_no": None, "extraction": "fan", "sequencer": unent(seq),
            })


class Timeout(Exception):
    pass


def why(mxart, rel):
    """load_any only returns None; redo its steps to recover the first error code."""
    try:
        data = open(os.path.join(HERE, rel), "rb").read()
        ts = mxart.read_midi(data)["timesigs"]
        num, den = ts[0][1:] if ts else (4, 4)
        if (16 * num) % den:
            return "time signature %d/%d not on a sixteenth grid" % (num, den)
        doc = mxart.parse(mxart.from_midi(data, 16 * num // den)[0], rel)
        s = str(doc.errors[0]) if doc.errors else "no errors reported"
        m = re.search(r"(E_[A-Z_]+: .*?)['\"]?\)?$", s)
        return re.sub(r"\d+", "N", m.group(1) if m else s)[:80]
    except Exception as ex:  # noqa
        return "EXC " + type(ex).__name__


def validate(entries):
    sys.path.insert(0, "/home/user/mxart-repo")
    import mxart

    def onalarm(*a):
        raise Timeout()
    signal.signal(signal.SIGALRM, onalarm)
    for i, e in enumerate(entries):
        signal.alarm(120)
        try:
            d = mxart.load_any(os.path.join(HERE, e["file"]))
            e["loads"] = bool(d)
            if not e["loads"]:
                e["load_error"] = why(mxart, e["file"])
        except Timeout:
            e["loads"] = False
            e["load_error"] = "timeout >120s"
        except BaseException as ex:  # noqa
            if isinstance(ex, KeyboardInterrupt):
                raise
            e["loads"] = False
            e["load_error"] = "%s: %s" % (type(ex).__name__, str(ex)[:200])
        finally:
            signal.alarm(0)
        if i % 500 == 0:
            print("validated", i, "/", len(entries), flush=True)


def main():
    entries = []
    if os.path.isdir(MIDI):
        shutil.rmtree(MIDI)
    build_nes(entries)
    print("NES-MDB files:", len(entries), flush=True)
    if "--no-fan" not in sys.argv:
        build_fan(entries)
    print("total files:", len(entries), flush=True)
    validate(entries)
    entries.sort(key=lambda e: e["file"])
    with open(os.path.join(HERE, "manifest.json"), "w") as f:
        json.dump(entries, f, indent=1, ensure_ascii=False)
    from collections import Counter
    c = Counter((e["subset"], e["extraction"], e["platform"], e["loads"]) for e in entries)
    for k in sorted(c):
        print(k, c[k])


if __name__ == "__main__":
    main()
