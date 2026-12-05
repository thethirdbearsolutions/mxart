from lib import *
from collections import Counter
import statistics as st
D = load()
for s in SETS:
    print("==", s)
    for p in D[s]:
        durs = Counter()
        for v in VOICES:
            for a, b, _, _ in p.voices.get(v, []): durs[b - a] += 1
        rng = {v: (nn(min(n[2] for n in p.voices[v])), nn(max(n[2] for n in p.voices[v]))) for v in VOICES if p.voices.get(v)}
        vels = {n[3] for v in p.voices.values() for n in v}
        gaps = sum(1 for v in VOICES for x, y in zip(p.voices[v], p.voices[v][1:]) if y[0] != x[1])
        ov = sum(1 for v in VOICES for x, y in zip(p.voices[v], p.voices[v][1:]) if y[0] < x[1])
        print(p.name, f"{p.num}/{p.den}", "div", p.raw["div"], "tempo", [round(6e7/t[1]) for t in p.tempos], "start", p.start, "bars", float(p.end / p.bar),
              "n", [len(p.voices.get(v, [])) for v in VOICES], "extra", [e[0] for e in p.extra], "vel", sorted(vels), "gaps", gaps, "ovl", ov)
        print("    durs", {float(k): v for k, v in sorted(durs.items())}, "rng", " ".join(f"{a}-{b}" for a, b in rng.values()))
