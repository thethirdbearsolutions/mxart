"""Phrase ends and cadences. A phrase end = a soprano note >= 2 beats (or followed by a rest), plus the final note.
Cadence label from the chord at the phrase end and the chord on the beat before, relative to the global key."""
from lib import *
from harm import *
from collections import Counter
import sys
D = load()
RN = {0: "I", 1: "bII", 2: "II", 3: "bIII", 4: "III", 5: "IV", 6: "#IV", 7: "V", 8: "bVI", 9: "VI", 10: "bVII", 11: "VII"}

def phrase_ends(p):
    unit = F(4, p.den)
    ns = p.voices["soprano"]
    out = []
    for i, n in enumerate(ns):
        last = i == len(ns) - 1
        gap = (not last) and ns[i + 1][0] > n[1]
        if last or gap or n[1] - n[0] >= 2 * unit - F(1, 4):
            out.append(n[0])
    return out

def rn(p, t, tonic):
    ps = sounding(p, t)
    if None in ps: return "?"
    r, q = chord([x % 12 for x in ps])
    if r is None: return "?"
    s = RN[(r - tonic) % 12]
    if q.startswith("m") and not q.startswith("mM"): s = s.lower()
    if q in ("dim", "hd7", "o7"): s = s.lower() + "o"
    if "7" in q: s += "7"
    inv = (ps[3] - r) % 12
    s += {0: "", 3: "6", 4: "6", 7: "64", 6: "64", 10: "2", 11: "2"}.get(inv, "?")
    return s

if __name__ == "__main__":
    for s in SETS:
        types = Counter(); plen = Counter(); finals = Counter(); pre = Counter(); sopdeg = Counter()
        npieces_c64 = 0
        for p in D[s]:
            (c, tonic, mode), _ = key_of(pc_hist(p))
            unit = F(4, p.den)
            pe = phrase_ends(p)
            labs = []
            prev = F(0)
            for t in pe:
                a = rn(p, t, tonic); b = rn(p, t - unit, tonic); c2 = rn(p, t - 2 * unit, tonic)
                root = a.rstrip("6427?o").upper()
                rb = b.rstrip("6427?o").upper()
                if root == "I" and rb in ("V", "VII"): k = "authentic"
                elif root == "V": k = "half"
                elif root == "I" and rb == "IV": k = "plagal"
                elif root == "VI" and rb == "V": k = "deceptive"
                elif root == "I": k = "to-I-other"
                else: k = "on-" + root
                types[k] += 1
                labs.append(f"{c2}-{b}-{a}@{float(t / p.bar) + 1:.2f}")
                plen[float((t - prev) / unit)] += 1; prev = t
            # final cadence formula
            t = pe[-1]
            fin = f"{rn(p, t - 2 * unit, tonic)} {rn(p, t - unit, tonic)} {rn(p, t, tonic)}"
            finals[fin] += 1
            sopdeg[(p.pitch_at("soprano", t) - tonic) % 12] += 1
            if len(sys.argv) > 1: print(s, p.name, mode, " | ".join(labs))
        print("==", s, "phrase ends:", sum(types.values()), dict(types.most_common()))
        print("   beats between phrase ends:", dict(sorted(plen.items())))
        print("   final formulas:", dict(finals.most_common()))
        print("   final soprano degree (semitones above tonic):", dict(sopdeg))
