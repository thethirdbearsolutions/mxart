"""Round 2 trials. Run from the repo root. Seed 2026 fixes sides, order, repeats and the identical pair."""
import sys, random, json, subprocess, os
sys.path.insert(0, "."); import mxart
OUT = sys.argv[1]; VER = "listening/round2/versions"; rng = random.Random(2026)
chosen = json.load(open(f"{VER}/chosen.json"))
def load(stem, tag):
    d = mxart.parse(open(f"{VER}/{stem}-{tag}.mx").read(), stem); assert not d.errors
    d.tempo = 76
    for t in d.tracks: t.program, t.vel = 19, 90
    return d
def notes(d): return {(t.name, n.start, n.dur, n.pitch) for t in d.tracks for n in t.notes}
pairs = [dict(stem=s, set=g, less=lo, more=hi) for g, lo, hi in (("A", "minus", "written"), ("B", "minus", "written"), ("C", "written", "plus")) for s in chosen[g]]
# balance which side carries more motion: 7 on X, 6 on Y, assigned at random
sides = ["X"] * 7 + ["Y"] * 6; rng.shuffle(sides)
for p, s in zip(pairs, sides): p["more_side"] = s
rng.shuffle(pairs)
# no two of the same set in a row where avoidable
for _ in range(200):
    if all(a["set"] != b["set"] for a, b in zip(pairs, pairs[1:])): break
    rng.shuffle(pairs)
repA = next(p for p in pairs if p["set"] == "A"); repB = next(p for p in pairs if p["set"] == "B")
extra = [dict(repA, kind="repeat", more_side="Y" if repA["more_side"] == "X" else "X"), dict(repB, kind="repeat", more_side="Y" if repB["more_side"] == "X" else "X"),
         dict(stem=chosen["C"][0], set="I", less="written", more="written", more_side="X", kind="identical")]
order = [dict(p, kind="pair") for p in pairs]
for e in extra:
    while True:
        pos = rng.randrange(8, len(order) + 1)
        near = [order[i]["stem"] for i in (pos - 1, pos) if 0 <= i < len(order)]
        first = next((i for i, o in enumerate(order) if o["stem"] == e["stem"]), -9)
        if e["stem"] not in near and pos - first >= 4: order.insert(pos, e); break
trials, key = [], {}
os.makedirs(f"{OUT}/audio", exist_ok=True)
for i, it in enumerate(order, 1):
    tid = f"r{i:02d}"
    lo, hi = load(it["stem"], it["less"]), load(it["stem"], it["more"])
    x, y = (hi, lo) if it["more_side"] == "X" else (lo, hi)
    for letter, d in (("x", x), ("y", y)):
        wav = f"{OUT}/audio/{tid}{letter}.wav"
        mxart.to_wav(d, wav)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", "aecho=0.8:0.6:70|130:0.22|0.12,volume=0.9", "-ac", "1", "-b:a", "96k", wav[:-4] + ".mp3"], check=True)
        os.remove(wav)
    diff = notes(lo) ^ notes(hi)
    spot = sorted({c[1] // lo.grid + 1 for c in diff})
    trials.append(dict(id=tid, bars=lo.nbars, beats=lo.num, barSec=round(lo.num * 60 / 76, 4), spot=spot))
    key[tid] = dict(piece=it["stem"], set=it["set"], kind=it["kind"], X=(it["more"] if it["more_side"] == "X" else it["less"]),
                    Y=(it["less"] if it["more_side"] == "X" else it["more"]), more_motion_side=None if it["kind"] == "identical" else it["more_side"])
json.dump(key, open(f"{OUT}/KEY_private.json", "w"), indent=1); json.dump(trials, open(f"{OUT}/trials.json", "w"))
print(json.dumps(trials)); print([(k, v["set"], v["kind"], v["piece"], v["more_motion_side"]) for k, v in key.items()])
