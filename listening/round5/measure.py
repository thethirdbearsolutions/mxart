"""Measure the 24 model pieces on the measures the predictions name. Group means only."""
import sys, glob, json, collections, statistics as st
sys.path.insert(0, "/home/user/mxart-repo"); import mxart
P = json.load(open("profile.json")); m = lambda xs: round(st.mean(xs), 1)
print("TUNES (corpus median: jig step %s third %s notes/bar %s; reel step %s third %s notes/bar %s)" % tuple(P[k][x][1] for k in ("jig", "reel") for x in ("step%", "third%", "notes_per_bar")))
for kind in ("jig", "reel"):
    for grp in ("plain", "informed"):
        R = collections.defaultdict(list)
        for f in sorted(glob.glob(f"model/tunes/{kind}_{grp}_*.mx")):
            d = mxart.load_any(f); ns = sorted(d.tracks[0].notes, key=lambda x: x.start); ps = [x.pitch for x in ns]; iv = [abs(b - a) for a, b in zip(ps, ps[1:])]; g = d.grid
            rhy = [tuple((x.start % g, x.dur) for x in ns if b * g <= x.start < (b + 1) * g) for b in range(d.nbars)]
            R["step%"].append(100 * sum(0 < i <= 2 for i in iv) / len(iv)); R["third%"].append(100 * sum(3 <= i <= 4 for i in iv) / len(iv)); R["notes_per_bar"].append(len(ns) / d.nbars)
            R["leap5+%"].append(100 * sum(i >= 7 for i in iv) / len(iv)); R["repeat%"].append(100 * sum(i == 0 for i in iv) / len(iv)); R["range"].append(max(ps) - min(ps))
            R["commonest_rhythm%"].append(100 * collections.Counter(rhy).most_common(1)[0][1] / d.nbars)
        print(" ", kind, grp, {k: (m(v), P[kind][k if k != "commonest_rhythm%" else "commonest_rhythm_bars%"][1]) for k, v in R.items()})
print("UEMATSU (corpus: p1 2.5 notes/s, p2 3.5, tr 3.0; tr step 18%, tr sounding 75%)"); U = P["uematsu_chip"]
for grp in ("plain", "informed"):
    for f in sorted(glob.glob(f"model/uematsu/{grp}_*.mx")):
        d = mxart.load_any(f); spc = float(d.cell_ticks) / mxart.PPQ * 60 / d.tempo; dur = d.nbars * d.grid * spc; T = {t.name: sorted(t.notes, key=lambda n: n.start) for t in d.tracks}
        row = {"tracks": [t.name + ":" + t.kind for t in d.tracks]}
        for k in ("p1", "p2", "tr"):
            ns = T.get(k, []); ps = [n.pitch for n in ns]; iv = [abs(b - a) for a, b in zip(ps, ps[1:])] or [0]
            row[k] = dict(nps=round(len(ns) / dur, 1), med=st.median(ps) if ps else None, step=round(100 * sum(0 < i <= 2 for i in iv) / len(iv)), snd=round(100 * sum(n.dur for n in ns) * spc / dur))
        row["chords"] = any(len({n.start for n in t.notes}) < len(t.notes) for t in d.tracks)
        print(" ", grp, f[-14:], row)
print("PIANO (corpus median: 2nd/7th 44, no third 30, top repeat 33, top step 22.5, >=4 pcs 22, outside scale 18, keeps bass 35)")
MAJ = {0, 2, 4, 5, 7, 9, 11}
for grp in ("plain", "informed"):
    R = collections.defaultdict(list)
    for f in sorted(glob.glob(f"model/tonepoem/{grp}_*.mx")):
        d = mxart.load_any(f); notes = [n for t in d.tracks for n in t.notes]; g = d.grid; beat = g // d.num; snd = collections.defaultdict(list)
        for n in notes:
            for k in range(n.dur): snd[n.start + k].append(n.pitch)
        son = [snd[c] for c in range(0, d.nbars * g, beat) if snd[c]]
        R["2nd/7th%"].append(100 * sum(any((a - b) % 12 in (1, 2, 10, 11) for a in s for b in s) for s in son) / len(son))
        R["no_third%"].append(100 * sum(not any((a - b) % 12 in (3, 4) for a in s for b in s) for s in son) / len(son))
        R["4+pcs%"].append(100 * sum(len({p % 12 for p in s}) >= 4 for s in son) / len(son))
        top = [max(s) for s in son]; iv = [abs(b - a) for a, b in zip(top, top[1:])]
        R["top_repeat%"].append(100 * sum(i == 0 for i in iv) / len(iv)); R["top_step%"].append(100 * sum(0 < i <= 2 for i in iv) / len(iv))
        pcs = collections.Counter(n.pitch % 12 for n in notes); best = max(range(12), key=lambda k: sum(c for p, c in pcs.items() if (p - k) % 12 in MAJ))
        R["outside_scale%"].append(100 * sum(c for p, c in pcs.items() if (p - best) % 12 not in MAJ) / sum(pcs.values()))
        lows = [min(p for c in range(b * g, (b + 1) * g) for p in snd.get(c, [999])) for b in range(d.nbars)]
        R["keeps_bass%"].append(100 * sum(a % 12 == b % 12 for a, b in zip(lows, lows[1:])) / (len(lows) - 1)); R["lowest"].append(min(n.pitch for n in notes)); R["meter"].append(f"{d.num}/{d.den} t{d.tempo}")
    print(" ", grp, {k: (m(v) if k != "meter" else v) for k, v in R.items()}, "| each 2nd/7th:", [round(x) for x in R["2nd/7th%"]], "top repeat:", [round(x) for x in R["top_repeat%"]], "no third:", [round(x) for x in R["no_third%"]])
