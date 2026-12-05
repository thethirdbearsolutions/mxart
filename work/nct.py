"""Dissonance treatment. For every dissonant note (against the bass or forming 2nd/7th/tritone-with-bass etc.)
classify by how it is approached and left: passing, neighbour, suspension, anticipation, appoggiatura/escape/leap, chord 7th."""
from lib import *
from harm import *
from collections import Counter
import sys
D = load()

def best_chord(pcs_w):
    """choose triad/7th that covers most weight; return set of chord pcs"""
    best = (-1, None)
    for r in range(12):
        for q in ((0, 4, 7), (0, 3, 7), (0, 3, 6), (0, 4, 7, 10), (0, 3, 7, 10), (0, 3, 6, 10), (0, 3, 6, 9), (0, 4, 7, 11)):
            cs = {(r + x) % 12 for x in q}
            w = sum(v for k, v in pcs_w.items() if k in cs) - 0.01 * len(q) - sum(0.5 for x in cs if x not in pcs_w)
            if w > best[0]: best = (w, cs)
    return best[1]

def classify(p):
    """returns list of (kind, t, voice, detail) for notes not in the best-fit chord of their slice"""
    out = []
    sl = p.slices()
    ts = [x[0] for x in sl] + [p.end]
    unit = F(4, p.den)
    for k, (t, ps, att) in enumerate(sl):
        if None in ps: continue
        r, q = chord([x % 12 for x in ps])
        if q != "other" and "7" not in q: continue
        if "7" in q:
            # chord seventh: prepared? resolved?
            for i in range(4):
                iv = (ps[i] - r) % 12
                if iv in (10, 11, 9) and q != "o7":
                    nxt = next((b[i] for (_, b, _) in sl[k + 1:] if b[i] != ps[i]), None)
                    prv = next((b[i] for (_, b, _) in reversed(sl[:k]) if b[i] != ps[i]), None)
                    prepared = not att[i]
                    res = nxt is not None and nxt - ps[i] in (-1, -2)
                    out.append(("7th:" + ("prep" if prepared else "step" if prv is not None and abs(prv - ps[i]) <= 2 else "leapt") + ("+res" if res else "+UNRES"), t, VOICES[i][0], nn(ps[i])))
            continue
        w = Counter()
        for x in ps: w[x % 12] += 1
        cs = best_chord(w)
        for i in range(4):
            if ps[i] % 12 in cs: continue
            v = VOICES[i]
            ns = p.voices[v]
            j = next(j for j, n in enumerate(ns) if n[0] <= t < n[1])
            n = ns[j]
            prv = ns[j - 1][2] if j > 0 and ns[j - 1][1] == n[0] else None
            nxt = ns[j + 1][2] if j + 1 < len(ns) and ns[j + 1][0] == n[1] else None
            onbeat = (t / unit).denominator == 1
            held = n[0] < t
            if held:
                kind = "susp" + ("+res" if nxt is not None and nxt - n[2] in (-1, -2) else "+up" if nxt is not None and nxt - n[2] in (1, 2) else "+UNRES")
            elif prv is None or nxt is None: kind = "edge"
            else:
                a, b = n[2] - prv, nxt - n[2]
                if abs(a) <= 2 and abs(b) <= 2 and a and b:
                    kind = ("passing" if (a > 0) == (b > 0) else "neighbour")
                elif a == 0: kind = "repeated(susp-like)" + ("+res" if b in (-1, -2) else "+UNRES")
                elif b == 0: kind = "anticipation"
                elif abs(a) > 2 and abs(b) <= 2: kind = "appoggiatura"
                elif abs(a) <= 2 and abs(b) > 2: kind = "escape/LEFT-BY-LEAP"
                else: kind = "LEAP-BOTH"
            out.append((("on:" if onbeat else "off:") + kind, t, v[0], f"{nn(n[2])} in {' '.join(nn(x) for x in ps)}"))
    return out

if __name__ == "__main__":
    tab = {}
    for s in SETS:
        c = Counter()
        for p in D[s]:
            for f in classify(p):
                c[f[0]] += 1
                if len(sys.argv) > 1 and any(a in f[0] for a in sys.argv[1:]): print(s, p.name, f[0], p.loc(f[1]), f[2], f[3])
        tab[s] = c
    ks = sorted({k for c in tab.values() for k in c})
    print("kind".ljust(34) + "".join(f"{s:>6}" for s in SETS))
    for k in ks: print(k.ljust(34) + "".join(f"{tab[s][k]:>6}" for s in SETS))
