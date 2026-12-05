"""Per-set descriptive measurements: rhythm, texture, harmony, melody, phrase structure."""
from lib import *
from harm import *
from collections import Counter
import statistics as st, math

D = load()
def mean(x): return sum(x) / len(x) if x else float("nan")
def ent(c):
    n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values()) if n else 0

def piece_metrics(p):
    m = {}
    (c, tonic, mode), _ = key_of(pc_hist(p))
    m["keyfit"] = c
    scale = {(tonic + x) % 12 for x in ([0, 2, 4, 5, 7, 9, 11] if mode == "maj" else [0, 2, 3, 5, 7, 8, 10, 11])}
    notes = [(v, n) for v in VOICES for n in p.voices[v]]
    tot = sum(float(n[1] - n[0]) for _, n in notes)
    m["chromatic%"] = 100 * sum(float(n[1] - n[0]) for _, n in notes if n[2] % 12 not in scale) / tot
    m["bars"] = float(p.end / p.bar)
    nb = len(beats(p))
    for v in VOICES:
        ns = p.voices[v]
        m[f"notes/beat {v[0]}"] = len(ns) / nb
        iv = [abs(b[2] - a[2]) for a, b in zip(ns, ns[1:])]
        m[f"step% {v[0]}"] = 100 * sum(1 for x in iv if 1 <= x <= 2) / len(iv)
        m[f"rep% {v[0]}"] = 100 * sum(1 for x in iv if x == 0) / len(iv)
        m[f"leap>=4th% {v[0]}"] = 100 * sum(1 for x in iv if x >= 5) / len(iv)
        m[f"range {v[0]}"] = max(n[2] for n in ns) - min(n[2] for n in ns)
        m[f"mean {v[0]}"] = mean([n[2] for n in ns])
    m["sub-beat notes%"] = 100 * sum(1 for _, n in notes if n[1] - n[0] < F(4, p.den)) / len(notes)
    # texture: share of beat onsets where all four voices attack together
    sl = p.slices()
    m["all4 attack%"] = 100 * sum(1 for t, ps, att in sl if all(att)) / len(sl)
    off = [x for x in sl if (x[0] / F(4, p.den)).denominator > 1]
    m["offbeat slices%"] = 100 * len(off) / len(sl)
    m["offbeat multi-voice%"] = 100 * sum(1 for t, ps, att in off if sum(att) >= 2) / len(off) if off else 0
    # which voice carries the sub-beat motion
    sb = Counter(v for v, n in notes if n[1] - n[0] < F(4, p.den))
    for v in VOICES: m[f"subbeat share {v[0]}"] = 100 * sb[v] / max(1, sum(sb.values()))
    # harmony on beats
    ch = []
    for t in beats(p):
        ps = sounding(p, t)
        if None in ps: ch.append(None); continue
        r, q = chord([x % 12 for x in ps])
        inv = None if r is None else (ps[3] - r) % 12
        ch.append((r, q, inv))
    ok = [c for c in ch if c]
    m["triad%"] = 100 * sum(1 for c in ok if c[1] in ("M", "m", "M(no5)", "m(no5)")) / len(ok)
    m["7th%"] = 100 * sum(1 for c in ok if "7" in c[1]) / len(ok)
    m["dim/aug%"] = 100 * sum(1 for c in ok if c[1] in ("dim", "aug")) / len(ok)
    m["other%"] = 100 * sum(1 for c in ok if c[1] == "other") / len(ok)
    lab = [c for c in ok if c[0] is not None]
    m["root pos%"] = 100 * sum(1 for c in lab if c[2] == 0) / len(lab)
    m["1st inv%"] = 100 * sum(1 for c in lab if c[2] in (3, 4)) / len(lab)
    m["6/4%"] = 100 * sum(1 for c in lab if c[2] == 7 and c[1] in ("M", "m")) / len(lab)
    m["chord change/beat"] = sum(1 for a, b in zip(ch, ch[1:]) if a and b and a[:2] != b[:2]) / max(1, len(ch) - 1)
    m["bass change/beat"] = sum(1 for a, b in zip(beats(p), beats(p)[1:]) if p.pitch_at("bass", a) != p.pitch_at("bass", b)) / (nb - 1)
    deg = Counter(((c[0] - tonic) % 12, c[1][0] if c[1][0] in "Mm" else c[1]) for c in lab)
    m["chord entropy"] = ent(deg)
    m["distinct chords"] = len(deg)
    # root motion
    rm = Counter((b[0] - a[0]) % 12 for a, b in zip(ch, ch[1:]) if a and b and a[0] is not None and b[0] is not None and a[0] != b[0])
    n = sum(rm.values())
    m["root down5%"] = 100 * rm[5] / n; m["root up5%"] = 100 * rm[7] / n
    m["root step%"] = 100 * (rm[1] + rm[2] + rm[10] + rm[11]) / n; m["root 3rd%"] = 100 * (rm[3] + rm[4] + rm[8] + rm[9]) / n
    # complete triads: doubling
    dbl = Counter()
    for t in beats(p):
        ps = sounding(p, t)
        if None in ps: continue
        r, q = chord([x % 12 for x in ps])
        if q in ("M", "m"):
            cnt = Counter((x - r) % 12 for x in ps)
            d = [k for k, v in cnt.items() if v == 2]
            dbl["root" if d == [0] else "third" if d and d[0] in (3, 4) else "fifth" if d == [7] else "x"] += 1
        elif q in ("M(no5)", "m(no5)"): dbl["no5"] += 1
    n = sum(dbl.values())
    for k in ("root", "third", "fifth", "no5"): m[f"dbl {k}%"] = 100 * dbl[k] / n
    # outer-voice motion
    mo = Counter()
    for (t0, a, _), (t1, b, _) in zip(sl, sl[1:]):
        if None in (a[0], a[3], b[0], b[3]): continue
        ds, db = b[0] - a[0], b[3] - a[3]
        if ds == 0 and db == 0: continue
        mo["oblique" if ds == 0 or db == 0 else "similar" if (ds > 0) == (db > 0) else "contrary"] += 1
    n = sum(mo.values())
    m["SB contrary%"] = 100 * mo["contrary"] / n; m["SB similar%"] = 100 * mo["similar"] / n
    # vertical dissonance: share of slice-time with a 2nd/7th/tritone between any pair
    dis = 0; tt = 0
    ts = [x[0] for x in sl] + [p.end]
    for (t, ps, att), t2 in zip(sl, ts[1:]):
        if None in ps: continue
        d = float(t2 - t); tt += d
        if any(((a - b) % 12) in (1, 2, 10, 11, 6) for i, a in enumerate(ps) for b in ps[i + 1:]): dis += d
    m["dissonant time%"] = 100 * dis / tt
    # phrase ends: beats where all four voices hold >= 2 beats (or bar-long) from a common attack
    unit = F(4, p.den)
    cad = [t for t, ps, att in sl if all(att) and all(any(n[0] == t and n[1] - n[0] >= F(7, 4) * unit / 1 for n in p.voices[v]) for v in VOICES)]
    m["n long chords"] = len(cad)
    return m, cad, tonic, mode

if __name__ == "__main__":
    rows = {}
    for s in SETS:
        ms = [piece_metrics(p)[0] for p in D[s]]
        for k in ms[0]:
            rows.setdefault(k, []).append((mean([m[k] for m in ms]), st.pstdev([m[k] for m in ms])))
    print("metric".ljust(24) + "".join(f"{s:>16}" for s in SETS))
    for k, v in rows.items():
        print(k.ljust(24) + "".join(f"{a:>10.2f}±{b:<5.2f}" for a, b in v))
