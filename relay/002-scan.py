"""Blind scan of packet 2. Part 1: the lint as shipped. Part 2: ad-hoc analysis written for this packet."""
import glob, os, sys, json
sys.path.insert(0, "/home/user/mxart-repo"); sys.path.insert(0, "/home/user/mxart-repo/listening/round2"); sys.path.insert(0, "/home/user/mxbench")
import mxart, make_versions as mv, extra
from collections import Counter
V = mv.V; N = lambda p: mxart.name_of(p)
def load(path):
    data = open(path, "rb").read(); ts = mxart.read_midi(data)["timesigs"]; grid = ts[0][1] * 16 // ts[0][2]
    text, notes = mxart.from_midi(data, grid)
    d0 = mxart.parse(text, path)
    flat = [(n.start, n.dur, n.pitch) for t in d0.tracks for n in t.notes]
    tonic, mode = extra.key_of(flat)
    d = mv.parse(text, os.path.basename(path)[:-4], f"{tonic} {mode}")
    return d, [n for n in notes if "WARNING" in n]
def at(d, v):
    m = {}
    for n in mv.track(d, v).notes:
        for k in range(n.dur): m[n.start + k] = n
    return m
def scan(path):
    d, imp = load(path); g = d.grid; c = g // d.num; total = max(n.start + n.dur for t in d.tracks for n in t.notes)
    info, warn = mxart.lint(d, None, harmony=True)
    codes = Counter(w.split()[0] for w in warn if "held" not in w); held = sum("held" in w for w in warn)
    A = {v: at(d, v) for v in V}; ev = []
    # ad hoc
    contrary = beatpar = restpar = direct = cross = 0
    for i, a in enumerate(V):
        for b in V[i + 1:]:
            na, nb = sorted(mv.track(d, a).notes, key=lambda n: n.start), mv.track(d, b).notes
            for cell in range(1, total):
                x0, y0, x1, y1 = A[a].get(cell - 1), A[b].get(cell - 1), A[a].get(cell), A[b].get(cell)
                if x0 and y0 and x1 and y1 and x0.pitch != x1.pitch and y0.pitch != y1.pitch:
                    i0, i1 = (x0.pitch - y0.pitch) % 12, (x1.pitch - y1.pitch) % 12
                    if i0 == i1 and i0 in (0, 7) and (x1.pitch - x0.pitch) * (y1.pitch - y0.pitch) < 0:
                        contrary += 1; ev.append(f"contrary {'5th' if i0 else '8ve'} {a[0]}/{b[0]} {d.where(cell)}")
                    if a == "soprano" and b == "bass" and i1 in (0, 7) and i0 != i1 and (x1.pitch - x0.pitch) * (y1.pitch - y0.pitch) > 0 and abs(x1.pitch - x0.pitch) > 2:
                        direct += 1
            for bt in range(c, total, c):          # beat to beat, not adjacent in cells
                x0, y0, x1, y1 = A[a].get(bt - c), A[b].get(bt - c), A[a].get(bt), A[b].get(bt)
                if x0 and y0 and x1 and y1 and x0.pitch != x1.pitch and y0.pitch != y1.pitch:
                    i0, i1 = (x0.pitch - y0.pitch) % 12, (x1.pitch - y1.pitch) % 12
                    adj = A[a].get(bt - 1), A[b].get(bt - 1)
                    if i0 == i1 and i0 in (0, 7) and (x1.pitch - x0.pitch) * (y1.pitch - y0.pitch) > 0 and adj[0] and adj[1] and (adj[0] is not x0 or adj[1] is not y0):
                        beatpar += 1; ev.append(f"beat-to-beat {'5th' if i0 else '8ve'} {a[0]}/{b[0]} {d.where(bt)}")
            if V.index(b) == i + 1:
                run = 0
                for cell in range(total):
                    x, y = A[a].get(cell), A[b].get(cell)
                    if x and y and y.pitch > x.pitch:
                        if not run: ev.append(f"cross {b[0]}>{a[0]} {d.where(cell)}")
                        run += 1; cross += 1
                    else: run = 0
    # chords on beats
    nontriad = nothird = 0; chords = []
    for bt in range(0, total, c):
        pcs = {A[v][bt].pitch % 12 for v in V if A[v].get(bt)}
        best = None
        for root in range(12):
            for q, third in (("", 4), ("m", 3), ("dim", 3)):
                fifth = 6 if q == "dim" else 7; tones = {root, (root + third) % 12, (root + fifth) % 12}
                if pcs <= tones | {(root + 10) % 12, (root + 11) % 12} and root in pcs:
                    sc = len(pcs & tones) + (0.5 if q != "dim" else 0)
                    if best is None or sc > best[0]: best = (sc, root, q, (root + third) % 12 in pcs)
        if best is None: nontriad += 1; ev.append(f"no chord {d.where(bt)} {sorted(N(A[v][bt].pitch) for v in V if A[v].get(bt))}")
        elif not best[3] and len(pcs) >= 2: nothird += 1; ev.append(f"no third {d.where(bt)}")
        chords.append(best)
    last = total - 1; fin = {v: A[v].get(last) for v in V}; fpcs = sorted({n.pitch % 12 for n in fin.values() if n})
    ends = "tonic" if fin["bass"] and fin["bass"].pitch % 12 == d.key[0] and d.key[0] in fpcs else "OFF"
    # per voice
    pv = {}
    for v in V:
        ns = sorted(mv.track(d, v).notes, key=lambda n: n.start); ps = [n.pitch for n in ns]
        iv = [b - a for a, b in zip(ps, ps[1:])]
        gaps = sum(1 for a, b in zip(ns, ns[1:]) if b.start > a.start + a.dur)
        odd = sum(1 for n in ns if n.start % (c // 2) or n.dur % (c // 2))
        big = [(d.where(ns[i + 1].start), x) for i, x in enumerate(iv) if abs(x) >= 9 or abs(x) == 6]
        for wh, x in big: ev.append(f"leap {v[0]} {x:+d} {wh}")
        pv[v] = dict(n=len(ns), off=sum(n.start % c != 0 for n in ns), gaps=gaps, odd=odd, rep=sum(x == 0 for x in iv), lo=min(ps), hi=max(ps), start=ns[0].start)
    offkey = [n for v in V for n in mv.track(d, v).notes if not d.in_key(n.pitch)]
    return dict(d=d, bars=total / g, key=f"{d.key[2]}{'m' if d.key[1] == 'minor' else ''}", codes=codes, held=held, contrary=contrary, beatpar=beatpar, direct=direct, cross=cross,
                nontriad=nontriad, nothird=nothird, ends=ends, pv=pv, offkey=len(offkey), ev=ev, warn=warn, imp=imp, offs=[(d.where(n.start), N(n.pitch)) for n in offkey][:6])
if __name__ == "__main__":
    rows = {}
    print(f"{'file':<10}{'bars':>5} {'key':<4}{'end':<6}| lint: {'P5':>3}{'P8':>3}{'hld':>4}{'LEAP':>5}{'MONO':>5}{'LATE':>5}{'EMPT':>5} harm:{'CL':>3}{'OK':>3}{'CR':>3} | adhoc: {'ctr':>3}{'b2b':>4}{'dir':>4}{'noch':>5}{'no3':>4} | off-beat s/a/t/b   gaps  odd   16ths  start")
    for p in sorted(glob.glob("/home/user/relay2/blind-2/files/*.mid")):
        r = scan(p); k = os.path.basename(p)[:-4]; rows[k] = r; c = r["codes"]; pv = r["pv"]
        print(f"{k:<10}{r['bars']:>5g} {r['key']:<4}{r['ends']:<6}|       {c['W_PARALLEL_5TH']:>3}{c['W_PARALLEL_8VE']:>3}{r['held']:>4}{c['W_LEAP']:>5}{c['W_MONOTONE']:>5}{c['W_LATE_VOICE']:>5}{c['W_EMPTY_BAR']:>5}      {c['W_CLASH']:>3}{c['W_OFF_KEY']:>3}{c['W_CROSSING']:>3} |        {r['contrary']:>3}{r['beatpar']:>4}{r['direct']:>4}{r['nontriad']:>5}{r['nothird']:>4} | "
              f"{'/'.join(str(pv[v]['off']) for v in V):<16} {'/'.join(str(pv[v]['gaps']) for v in V):<8} {sum(pv[v]['odd'] for v in V):>3}   {'/'.join(str(pv[v]['start']) for v in V)}")
    import pickle
    json.dump({k: dict(ev=r["ev"], warn=r["warn"], offs=r["offs"], imp=r["imp"]) for k, r in rows.items()}, open("/home/user/relay2/scan.json", "w"), indent=1)
