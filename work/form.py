"""Formula and form: soprano bar-rhythm templates, phrase-rhythm sameness, within-piece repetition,
cross-piece n-gram sharing inside a set, six-four usage, melodic climax, tonal plan."""
from lib import *
from harm import *
from cadence import phrase_ends, rn
from collections import Counter
import itertools
D = load()
def mean(x): return sum(x) / len(x) if x else float("nan")

def bar_rhythms(p, v):
    out = []
    nb = int(-(-p.end // p.bar))
    for b in range(nb):
        t0, t1 = b * p.bar, (b + 1) * p.bar
        out.append(tuple((float(n[0] - t0), float(min(n[1], t1) - n[0])) for n in p.voices[v] if t0 <= n[0] < t1))
    return out

for s in SETS:
    rh = Counter(); tot = 0; perpiece = []; climax = []; rep = []; sixfour = Counter(); plan = Counter(); picardy = [0, 0]
    grams = []
    for p in D[s]:
        br = bar_rhythms(p, "soprano")
        rh.update(br); tot += len(br)
        perpiece.append(len(set(br)))
        ns = p.voices["soprano"]
        top = max(n[2] for n in ns)
        climax.append(sum(1 for n in ns if n[2] == top))
        # within-piece repetition: share of bars whose 4-voice content equals an earlier bar exactly
        nb = int(-(-p.end // p.bar)); seen = set(); r = 0
        for b in range(nb):
            t0 = b * p.bar
            key = tuple((v, float(n[0] - t0), n[2]) for v in VOICES for n in p.voices[v] if t0 <= n[0] < t0 + p.bar)
            if key in seen: r += 1
            seen.add(key)
        rep.append(100 * r / nb)
        iv = [b[2] - a[2] for a, b in zip(ns, ns[1:])]
        grams.append({tuple(iv[i:i + 6]) for i in range(len(iv) - 5)})
        (c, tonic, mode), _ = key_of(pc_hist(p))
        # six-four classification on beats
        bt = beats(p)
        for i, t in enumerate(bt):
            ps = sounding(p, t)
            if None in ps: continue
            r_, q = chord([x % 12 for x in ps])
            if q in ("M", "m") and (ps[3] - r_) % 12 == 7:
                prev = p.pitch_at("bass", bt[i - 1]) if i else None
                nxt = p.pitch_at("bass", bt[i + 1]) if i + 1 < len(bt) else None
                nps = sounding(p, bt[i + 1]) if i + 1 < len(bt) else None
                nr = chord([x % 12 for x in nps])[0] if nps and None not in nps else None
                if nxt is not None and nxt % 12 == ps[3] % 12 and nr == ps[3] % 12: k = "cadential (-> root chord on same bass)"
                elif prev is not None and nxt is not None and abs(prev - ps[3]) <= 2 and abs(nxt - ps[3]) <= 2 and prev != ps[3] and nxt != ps[3]: k = "passing"
                elif prev == ps[3] or nxt == ps[3]: k = "pedal/held bass"
                else: k = "UNPREPARED (bass leaps)"
                sixfour[k] += 1
        if mode == "min":
            last_t = max(n[0] for v in p.voices.values() for n in v)
            r_, q = chord([x % 12 for x in sounding(p, last_t) if x is not None])
            picardy[1] += 1; picardy[0] += q.startswith("M")
        unit = F(4, p.den)
        pe = phrase_ends(p)
        plan[" ".join(rn(p, t, tonic).rstrip("6427?o").upper() or "?" for t in pe)] += 1
    share = [len(a & b) / max(1, min(len(a), len(b))) for a, b in itertools.combinations(grams, 2)]
    print("==", s)
    print("  soprano bar-rhythm types:", len(rh), "over", tot, "bars; top:", [(k, v) for k, v in rh.most_common(3)])
    print(f"  top-2 rhythm templates cover {100 * sum(v for _, v in rh.most_common(2)) / tot:.0f}% of bars; distinct rhythms per piece {mean(perpiece):.1f}")
    print(f"  times the top soprano note is hit: mean {mean(climax):.1f}; exact bar repeats: {mean(rep):.1f}% of bars")
    print(f"  soprano interval 6-gram sharing between piece pairs: {100 * mean(share):.1f}%")
    print("  six-four:", dict(sixfour))
    print("  minor pieces ending major:", picardy)
    print("  cadence-goal plans:", dict(plan.most_common(4)))
