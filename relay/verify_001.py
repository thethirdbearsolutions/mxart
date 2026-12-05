"""Check the blind reader's new findings on the full corpora, with code written independently of theirs."""
import glob, json, os, statistics as st, sys
sys.path.insert(0, "."); sys.path.insert(0, "listening/round2"); sys.path.insert(0, "bench/sentence-motion")
import mxart, make_versions as mv, score
from collections import Counter
def sets():
    out = {}
    meta = json.load(open(f"{mv.BACH_DIR}/meta.json"))
    out["Bach, 36 whole chorales"] = [mv.load(f"{mv.BACH_DIR}/{k}", f"{meta[k]['key']} {meta[k]['mode']}") for k in sorted(meta) if k.startswith("chorale/")]
    for label, pat in (("no sentence", "bench/model/chorale/c*.mid"), ("parallel-fifths sentence", "bench/model/chorale_hint/d*.mid"), ("motion sentence", "bench/model/chorale_motion/e*.mid")):
        out[label] = [mv.load(p, score.KEYS[os.path.basename(p)[:-4]]) for p in sorted(glob.glob(pat)) if "c13" not in p]
    return out
def at(d, v):
    m = {}
    for n in mv.track(d, v).notes:
        for k in range(n.dur): m[n.start + k] = n
    return m
def direct(d):
    """Outer voices move the same way into a perfect fifth or octave that was not one before, the soprano moving by more than a step."""
    S, B = at(d, "soprano"), at(d, "bass"); n = 0; moves = 0
    for c in range(1, d.nbars * d.grid):
        s0, b0, s1, b1 = S.get(c - 1), B.get(c - 1), S.get(c), B.get(c)
        if not (s0 and b0 and s1 and b1) or s0.pitch == s1.pitch or b0.pitch == b1.pitch: continue
        moves += 1
        if (s1.pitch - s0.pitch) * (b1.pitch - b0.pitch) > 0 and (s1.pitch - b1.pitch) % 12 in (0, 7) and (s0.pitch - b0.pitch) % 12 != (s1.pitch - b1.pitch) % 12 and abs(s1.pitch - s0.pitch) > 2:
            n += 1
    return n, moves
def doubled_leading(d):
    """Beats where two voices sound the leading tone (the raised seventh) at once."""
    lt = (d.key[0] + 11) % 12; c = d.grid // d.num; maps = [at(d, v) for v in mv.V]; n = 0
    for b in range(0, d.nbars * d.grid, c):
        n += sum(1 for m in maps if m.get(b) and m[b].pitch % 12 == lt) >= 2
    return n
def plan(d):
    """The soprano's rhythm, bar by bar, as a string; and whether the piece ends on its tonic with a major third."""
    sop = mv.track(d, "soprano"); c = d.grid // d.num; bars = []
    for b in range(d.nbars):
        ns = [n for n in sop.notes if b * d.grid <= n.start < (b + 1) * d.grid]
        bars.append(" ".join(f"{n.dur / c:g}" for n in ns))
    last = max(n.start + n.dur for v in mv.V for n in mv.track(d, v).notes) - 1      # the last sounding cell
    final = sorted({m[last].pitch % 12 for m in [at(d, v) for v in mv.V] if m.get(last)})
    tonic_end = bool(final) and d.key[0] in final and at(d, "bass").get(last) is not None and at(d, "bass")[last].pitch % 12 == d.key[0]
    picardy = d.key[1] == "minor" and (d.key[0] + 4) % 12 in final
    return bars, tonic_end, picardy
print(f"{'':<26}{'pieces':>7}{'direct 5ths/8ves, outer':>26}{'per 1000 outer moves':>22}{'doubled leading tone':>22}{'end on tonic':>14}{'minor w/ major 3rd':>20}{'bars in the top 2 soprano rhythms':>36}")
for label, docs in sets().items():
    dn = dm = dl = te = pic = minor = 0; rhy = Counter(); nb = 0
    for d in docs:
        a, b = direct(d); dn += a; dm += b; dl += doubled_leading(d)
        bars, t, p = plan(d); te += t; minor += d.key[1] == "minor"; pic += p
        rhy.update(bars); nb += len(bars)
    top2 = sum(c for _, c in rhy.most_common(2))
    print(f"{label:<26}{len(docs):>7}{dn:>26}{1000 * dn / dm:>22.1f}{dl:>22}{te:>9} of {len(docs):<3}{pic:>12} of {minor:<4}{100 * top2 / nb:>28.0f}%   {[r for r, _ in rhy.most_common(2)]}")
