"""Round 3: the same chorale in strict time and with a pause at each phrase end. Run from the repo root:
    python3 listening/round3/make_breath.py OUTDIR
Seed 303 fixes sides, order, the repeat and the identical pair."""
import copy, json, os, random, subprocess, sys
sys.path.insert(0, "."); import mxart
R = "repair/orig"; STEMS = ["c09", "c03", "c07", "c06", "c04", "c10"]; OUT = sys.argv[1]; rng = random.Random(303)
def load(stem):
    d = mxart.parse(open(f"{R}/{stem}.mx").read(), stem); assert not d.errors
    d.tempo = 76
    for t in d.tracks: t.program, t.vel = 19, 90
    return d
def phrase_ends(d):
    """Cells (bar lines) where the soprano's last note of the bar lasts a beat and a half or more and runs to the bar line
    (or stops within a quarter-beat of it)."""
    c = d.grid // d.num; sop = next(t for t in d.tracks if t.name == "soprano"); out = []
    for b in range(d.nbars):
        ns = [n for n in sop.notes if b * d.grid <= n.start < (b + 1) * d.grid]
        if not ns: continue
        last = max(ns, key=lambda n: n.start); e = (b + 1) * d.grid
        if last.dur >= c + c // 2 and e - c // 4 <= last.start + last.dur <= e: out.append(e)
    return out
def breath(doc):
    d = copy.deepcopy(doc); c = d.grid // d.num; ends = phrase_ends(d); total = d.nbars * d.grid
    for e in sorted(ends, reverse=True):                    # work backwards so earlier cells stay valid
        last = e == total
        for t in d.tracks:
            for n in t.notes:
                if n.start >= e: n.start += c
                elif e - c // 4 <= n.start + n.dur <= e: n.dur = (e + c if last else e + c - c // 4) - n.start    # hold; leave the last quarter-beat silent
    d.nbars = -(-(total + c * len(ends)) // d.grid)
    return d, len(ends)
pairs = [dict(stem=s, breath_side=side) for s, side in zip(STEMS, rng.sample(["X", "X", "X", "Y", "Y", "Y"], 6))]
rng.shuffle(pairs)
rep = dict(pairs[0], kind="repeat", breath_side="Y" if pairs[0]["breath_side"] == "X" else "X")
order = [dict(p, kind="pair") for p in pairs]
order.insert(rng.randrange(4, 7), rep)
order.insert(rng.randrange(3, len(order) + 1), dict(stem="c05", kind="identical", breath_side=None))
os.makedirs(f"{OUT}/audio", exist_ok=True); trials, key = [], {}
for i, it in enumerate(order, 1):
    tid = f"b{i:02d}"; s = load(it["stem"]); b, n_ends = breath(s)
    x, y = (s, s) if it["kind"] == "identical" else ((b, s) if it["breath_side"] == "X" else (s, b))
    for letter, d in (("x", x), ("y", y)):
        wav = f"{OUT}/audio/{tid}{letter}.wav"; mxart.to_wav(d, wav)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", "aecho=0.8:0.6:70|130:0.22|0.12,volume=0.9", "-ac", "1", "-b:a", "96k", wav[:-4] + ".mp3"], check=True)
        os.remove(wav)
    beat = 60 / 76
    trials.append(dict(id=tid, bars=s.nbars, beats=s.num, secX=round(x.nbars * x.grid / (x.grid // x.num) * beat, 1), secY=round(y.nbars * y.grid / (y.grid // y.num) * beat, 1)))
    key[tid] = dict(piece=it["stem"], kind=it["kind"], breath_side=it["breath_side"], phrase_ends=n_ends)
json.dump(key, open(f"{OUT}/KEY_private.json", "w"), indent=1); json.dump(trials, open(f"{OUT}/trials.json", "w"))
print([(k, v["piece"], v["kind"], v["breath_side"], v["phrase_ends"]) for k, v in key.items()]); print(trials)
