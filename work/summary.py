"""Headline fault table: strict parallels split by whether they straddle a phrase boundary; per-piece hard-fault totals."""
from lib import *
from faults import faults
from cadence import phrase_ends
from collections import Counter
D = load()
HARD = ("par5", "par8", "doubled-LT", "tritone-leap", "big-leap", "range", "spacing>8ve")
for s in SETS:
    inside = across = 0; per = []; clean = 0; outer = 0
    for p in D[s]:
        fs = faults(p)
        unit = F(4, p.den)
        pe = phrase_ends(p)
        ns = p.voices["soprano"]
        starts = set()
        for t in pe:
            n = next(n for n in ns if n[0] == t)
            starts.add(n[1])
            nx = [m[0] for m in ns if m[0] >= n[1]]
            if nx: starts.add(nx[0])
        k = 0
        for f in fs:
            if f[0] in ("par5", "par8"):
                if f[1] in starts: across += 1
                else: inside += 1; k += 1
                if f[2] == "sb": outer += 1
        per.append((p.name[:4], sum(1 for f in fs if f[0] in ("par5", "par8"))))
        clean += not any(f[0] in ("par5", "par8") for f in fs)
    print(s, "strict par5/8 inside phrase:", inside, "across phrase boundary:", across, "outer-voice:", outer, "pieces with none:", clean, per)
