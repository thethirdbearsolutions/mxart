"""Key finding, chord labelling, and cadence/final checks."""
from lib import *
from collections import Counter
import math

MAJ = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
MIN = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]

def corr(a, b):
    ma, mb = sum(a) / 12, sum(b) / 12
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else 0

def pc_hist(p, t0=None, t1=None):
    h = [0.0] * 12
    for v in p.voices.values():
        for s, e, pi, _ in v:
            a, b = (s if t0 is None else max(s, t0)), (e if t1 is None else min(e, t1))
            if b > a: h[pi % 12] += float(b - a)
    return h

def key_of(h):
    """-> (score, tonic pc, mode), second best"""
    c = sorted(((corr(h, [prof[(i - t) % 12] for i in range(12)]), t, m) for t in range(12) for m, prof in (("maj", MAJ), ("min", MIN))), reverse=True)
    return c[0], c[1]

QUAL = {(0, 4, 7): "M", (0, 3, 7): "m", (0, 3, 6): "dim", (0, 4, 8): "aug",
        (0, 4, 7, 10): "7", (0, 4, 7, 11): "M7", (0, 3, 7, 10): "m7", (0, 3, 6, 10): "hd7", (0, 3, 6, 9): "o7",
        (0, 3, 7, 11): "mM7", (0, 4, 8, 10): "aug7", (0, 4, 8, 11): "augM7",
        (0, 4): "M(no5)", (0, 3): "m(no5)", (0, 7): "open5", (0,): "unison", (0, 4, 10): "7(no5)", (0, 7, 10): "7(no3)",
        (0, 3, 10): "m7(no5)", (0, 4, 11): "M7(no5)"}

def chord(pcs):
    """pcs: iterable of pitch classes -> (root, quality) or (None, 'other')"""
    s = sorted(set(pcs))
    best = None
    for r in s:
        rel = tuple(sorted((x - r) % 12 for x in s))
        if rel in QUAL:
            q = QUAL[rel]
            rank = list(QUAL.values()).index(q)
            if q in ("m(no5)",):  # ambiguous with M(no5) of other root (0,3) vs (0,9): prefer 3rd above root
                pass
            if best is None or rank < best[0]:
                best = (rank, r, q)
    return (best[1], best[2]) if best else (None, "other")

def beats(p):
    t = F(0); out = []
    unit = F(4, p.den)
    while t < p.end:
        out.append(t); t += unit
    return out

def sounding(p, t):
    return tuple(p.pitch_at(v, t) for v in VOICES)

if __name__ == "__main__":
    D = load()
    for s in SETS:
        print("==", s)
        for p in D[s]:
            (c, t, m), (c2, t2, m2) = key_of(pc_hist(p))
            # last sounding chord
            last_t = max(n[0] for v in p.voices.values() for n in v)
            fin = sounding(p, last_t)
            r, q = chord([x % 12 for x in fin if x is not None])
            first = sounding(p, p.start)
            r0, q0 = chord([x % 12 for x in first if x is not None])
            print(p.name, f"key {NAMES[t]} {m} ({c:.2f}; alt {NAMES[t2]} {m2} {c2:.2f})", "first", NAMES[r0] if r0 is not None else "?", q0,
                  "| final", " ".join(nn(x) if x else "." for x in fin), "=", NAMES[r] if r is not None else "?", q, "bass", nn(fin[3]) if fin[3] else None)
