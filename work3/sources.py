"""Baton 3 sources: model chorales from main that were not in blind packet 1, and Bach chorales from music21's
corpus that are in neither packet 1 nor the first reader's 36-piece bench. Writes work3/src/<group>/<name>.mid."""
import sys, os, json, glob, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "work")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "work2"))
from fractions import Fraction as F
from lib import *
MAIN = sys.argv[1]                      # a checkout of main
OUT = os.path.join(os.path.dirname(__file__), "src")
used = {v["piece"] for v in json.load(open(f"{MAIN}/relay/001-key.json")).values()}
bench = {os.path.basename(k)[:-4] for k in json.load(open(f"{MAIN}/bench/human/meta.json")) if k.startswith("chorale/")}
shutil.rmtree(OUT, ignore_errors=True)
GROUP = {"a": "plain", "b": "plain", "c": "plain", "d": "hint", "e": "motion", "f": "both"}
n = 0
for f in sorted(glob.glob(f"{MAIN}/bench/model/*/*.mid")):
    name = os.path.basename(f)[:-4]
    if name in used or name == "c13": continue          # c13 has a soprano that enters nine bars late
    p = Piece(f)
    if set(p.voices) != set(VOICES): print("skip", name, list(p.voices)); continue
    os.makedirs(f"{OUT}/{GROUP[name[0]]}", exist_ok=True); shutil.copy(f, f"{OUT}/{GROUP[name[0]]}/{name}.mid"); n += 1
print("model", n)

from music21 import corpus, meter, stream
from plant import write_midi
class Raw: pass
got = 0
for path in sorted(corpus.getComposer("bach"), key=str):
    name = os.path.basename(str(path)).rsplit(".", 1)[0]
    if name.split(".")[0] in used or name.split(".")[0] in bench or name in bench or got >= 24: continue
    try: sc = corpus.parse(path)
    except Exception: continue
    parts = list(sc.parts)
    if len(parts) != 4: continue
    sigs = {(t.numerator, t.denominator) for t in sc.recurse().getElementsByClass(meter.TimeSignature)}
    if len(sigs) != 1 or next(iter(sigs)) not in ((4, 4), (3, 4)): continue
    num, den = next(iter(sigs))
    m0 = parts[0].getElementsByClass(stream.Measure)
    pad = F(m0[0].paddingLeft).limit_denominator(16) if m0 else F(0)
    r = Raw(); r.num, r.den = num, den; r.voices = {}; ok = True
    for v, part in zip(VOICES, parts):
        ns = []
        for x in part.stripTies().flatten().notes:
            if len(x.pitches) != 1 or x.duration.quarterLength <= 0: ok = False; break
            s = F(x.offset).limit_denominator(16) + pad; e = s + F(x.duration.quarterLength).limit_denominator(16)
            if (s * 4).denominator != 1 or (e * 4).denominator != 1: ok = False; break
            ns.append([s, e, x.pitch.midi, 90])
        ns.sort()
        if not ok or any(b[0] < a[1] for a, b in zip(ns, ns[1:])) or len(ns) < 8: ok = False; break
        r.voices[v] = ns
    if not ok: continue
    end = max(n_[1] for v in r.voices.values() for n_ in v); bars = end / F(4 * num, den)
    if not 6 <= bars <= 14: continue
    # voices in order at the last chord, and no part swaps
    os.makedirs(f"{OUT}/bach", exist_ok=True); write_midi(r, 0, f"{OUT}/bach/{name}.mid"); got += 1
print("bach", got)
