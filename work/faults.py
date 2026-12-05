"""Voice-leading and texture faults per piece, aggregated per set. Every fault is (kind, time, voices, detail)."""
from lib import *
from harm import *
from collections import Counter, defaultdict
import itertools, sys, json

RANGE = {"soprano": (60, 81), "alto": (53, 74), "tenor": (48, 69), "bass": (40, 62)}  # C4-A5, F3-D5, C3-A4, E2-D4 (generous)
PAIRS = list(itertools.combinations(range(4), 2))

def faults(p):
    out = []
    sl = p.slices()
    (c, tonic, mode), _ = key_of(pc_hist(p))
    lt = (tonic + 11) % 12
    # per-slice vertical checks
    for t, ps, att in sl:
        if None in ps: continue
        S, A, T, B = ps
        for i in range(3):
            if ps[i] < ps[i + 1]:
                out.append(("crossing", t, VOICES[i][0] + VOICES[i + 1][0], f"{nn(ps[i])}<{nn(ps[i+1])}"))
        if S - A > 12: out.append(("spacing>8ve", t, "sa", f"{nn(S)}/{nn(A)}"))
        if A - T > 12: out.append(("spacing>8ve", t, "at", f"{nn(A)}/{nn(T)}"))
    for vi, v in enumerate(VOICES):
        lo, hi = RANGE[v]
        for s, e, pi, _ in p.voices[v]:
            if pi < lo or pi > hi: out.append(("range", s, v[0], nn(pi)))
        ns = p.voices[v]
        for x, y in zip(ns, ns[1:]):
            if y[0] != x[1]: continue
            iv = y[2] - x[2]
            a = abs(iv)
            if a == 6: out.append(("tritone-leap", y[0], v[0], f"{nn(x[2])}-{nn(y[2])}"))
            elif a in (10, 11) or a > 12: out.append(("big-leap", y[0], v[0], f"{nn(x[2])}-{nn(y[2])}"))
            elif a in (8, 9) and v != "bass" : out.append(("6th-leap", y[0], v[0], f"{nn(x[2])}-{nn(y[2])}"))
        # augmented second: 3 semitones between scale degrees b6 and #7 in minor
        if mode == "min":
            for x, y in zip(ns, ns[1:]):
                if y[0] == x[1] and {x[2] % 12, y[2] % 12} == {(tonic + 8) % 12, lt} and abs(y[2] - x[2]) == 3:
                    out.append(("aug2", y[0], v[0], f"{nn(x[2])}-{nn(y[2])}"))
    # motion checks between consecutive slices
    for (t0, a, _), (t1, b, att) in zip(sl, sl[1:]):
        if None in a or None in b: continue
        for i, j in PAIRS:
            di, dj = b[i] - a[i], b[j] - a[j]
            if di == 0 or dj == 0: 
                continue
            i0, i1 = (a[i] - a[j]) % 12, (b[i] - b[j]) % 12
            same = (di > 0) == (dj > 0)
            if i1 in (0, 7) and i0 == i1 and a[i] != a[j] and b[i] != b[j]:
                kind = ("par" if same else "anti") + ("8" if i1 == 0 else "5")
                out.append((kind, t1, VOICES[i][0] + VOICES[j][0], f"{nn(a[i])}/{nn(a[j])}->{nn(b[i])}/{nn(b[j])}"))
            elif i1 in (0, 7) and i0 == i1 and b[i] == b[j] and a[i] == a[j]:
                out.append(("par-unison", t1, VOICES[i][0] + VOICES[j][0], ""))
            # direct (hidden) 5th/8ve in outer voices with soprano leap
            if (i, j) == (0, 3) and same and i1 in (0, 7) and i0 != i1 and abs(di) > 2:
                out.append(("direct" + ("8" if i1 == 0 else "5"), t1, "sb", f"{nn(a[i])}/{nn(a[j])}->{nn(b[i])}/{nn(b[j])}"))
            # voice overlap
            if b[j] > a[i] or b[i] < a[j]:
                out.append(("overlap", t1, VOICES[i][0] + VOICES[j][0], f"{nn(a[i])}/{nn(a[j])}->{nn(b[i])}/{nn(b[j])}"))
        # leading tone: in outer voice within V chord, should rise to tonic
    # beat-level parallels (catch 5ths/8ves on successive beats hidden by passing notes)
    bt = [(t, sounding(p, t)) for t in beats(p)]
    for (t0, a), (t1, b) in zip(bt, bt[1:]):
        if None in a or None in b: continue
        for i, j in PAIRS:
            di, dj = b[i] - a[i], b[j] - a[j]
            if di == 0 or dj == 0 or (di > 0) != (dj > 0): continue
            i0, i1 = (a[i] - a[j]) % 12, (b[i] - b[j]) % 12
            if i1 in (0, 7) and i0 == i1:
                # only if not already adjacent-slice parallel
                if not any(f[0] in ("par5", "par8") and f[1] == t1 and f[2] == VOICES[i][0] + VOICES[j][0] for f in out):
                    out.append(("beatpar" + ("8" if i1 == 0 else "5"), t1, VOICES[i][0] + VOICES[j][0], f"{nn(a[i])}/{nn(a[j])}->{nn(b[i])}/{nn(b[j])}"))
    # chords on beats: quality, doubling
    for t, ps in bt:
        if None in ps: continue
        pcs = [x % 12 for x in ps]
        r, q = chord(pcs)
        if q == "other": out.append(("nonchord-on-beat", t, "satb", " ".join(nn(x) for x in ps)))
        if q in ("open5", "7(no3)"): out.append(("no-third", t, "satb", " ".join(nn(x) for x in ps)))
        if pcs.count(lt) >= 2 and q in ("M", "7", "dim", "M(no5)", "7(no5)") and r in ((tonic + 7) % 12, lt):
            out.append(("doubled-LT", t, "satb", " ".join(nn(x) for x in ps)))
        if q in ("M", "m") and (ps[3] % 12 - r) % 12 == 7:
            out.append(("six-four", t, "b", " ".join(nn(x) for x in ps)))
    # leading-tone resolution: LT in soprano or bass that then leaps or falls (not to tonic) at a chord change
    for v in ("soprano", "bass"):
        ns = p.voices[v]
        for x, y in zip(ns, ns[1:]):
            if x[2] % 12 == lt and y[0] == x[1]:
                r, q = chord([z % 12 for z in sounding(p, x[0]) if z is not None])
                if r == (tonic + 7) % 12 and q in ("M", "7", "M(no5)", "7(no5)") and y[2] - x[2] not in (1, 0):
                    out.append(("LT-unresolved", y[0], v[0], f"{nn(x[2])}-{nn(y[2])}"))
    # chordal 7th resolution: 7th of a V7-type chord should fall by step (any voice)
    for (t0, a, _), (t1, b, _) in zip(sl, sl[1:]):
        if None in a or None in b: continue
        r, q = chord([x % 12 for x in a])
        r2, q2 = chord([x % 12 for x in b])
        if q in ("7", "7(no5)") and (r2, q2) != (r, q) and r2 != r:
            for i in range(4):
                if (a[i] - r) % 12 == 10 and b[i] - a[i] not in (-1, -2, 0):
                    out.append(("7th-unresolved", t1, VOICES[i][0], f"{nn(a[i])}-{nn(b[i])}"))
    return out

MAJOR = ["par5", "par8", "crossing", "aug2", "tritone-leap", "big-leap", "range", "spacing>8ve", "nonchord-on-beat", "LT-unresolved", "7th-unresolved", "doubled-LT"]

if __name__ == "__main__":
    D = load()
    allf = {}
    kinds = Counter()
    for s in SETS:
        for p in D[s]:
            allf[(s, p.name)] = faults(p)
            kinds.update(f[0] for f in allf[(s, p.name)])
    ks = sorted(kinds)
    print("kind".ljust(18) + "".join(f"{s:>12}" for s in SETS) + "   (count / pieces affected)")
    for k in ks:
        row = k.ljust(18)
        for s in SETS:
            n = sum(1 for p in D[s] for f in allf[(s, p.name)] if f[0] == k)
            m = sum(1 for p in D[s] if any(f[0] == k for f in allf[(s, p.name)]))
            row += f"{n:>8}/{m:<3}"
        print(row)
    print("beats".ljust(18) + "".join(f"{sum(len(beats(p)) for p in D[s]):>8}    " for s in SETS))
    print("slices".ljust(18) + "".join(f"{sum(len(p.slices()) for p in D[s]):>8}    " for s in SETS))
    if len(sys.argv) > 1:
        for (s, n), fs in allf.items():
            p = next(q for q in D[s] if q.name == n)
            for f in fs:
                if f[0] in sys.argv[1:] or (sys.argv[1] == "all"):
                    print(s, n, f[0], p.loc(f[1]), f[2], f[3])
