"""Shipped checks and measures on every corpus file. One JSON record per file in rates.jsonl."""
import sys, json, os, signal, multiprocessing as mp
from itertools import combinations
sys.path.insert(0, "/home/user/mxart-repo")
import mxart
ROOT = "/home/user/corpora"

def one(job):
    s, r = job
    path = f"{ROOT}/{s}/{r['file']}"
    rec = dict(set=s, subset=r.get("subset"), file=r["file"], genre=r.get("genre"), composer=r.get("composer"),
               extraction=r.get("extraction"), n_parts=r.get("n_parts"))
    signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TimeoutError())); signal.alarm(60)
    try:
        d = mxart.load_any(path)
        if d is None: rec["err"] = "noload"; return rec
        tr = [t for t in d.tracks if t.kind == "track" and len(t.notes) >= 8]
        rec.update(bars=d.nbars, tracks=len(tr), meter=f"{d.num}/{d.den}")
        info, warn = mxart.lint(d, None)
        for code in ("W_LEAP", "W_MONOTONE", "W_RANGE", "W_REPEAT", "W_EMPTY_BAR"):
            rec[code] = sum(w.startswith(code) for w in warn)
        m = mxart.measures(d)
        if m: rec.update({k: round(v, 2) for k, v in m.items()})
        if 3 <= len(tr) <= 6 and d.grid % d.num == 0:
            tr.sort(key=lambda t: -sum(n.pitch for n in t.notes) / len(t.notes))
            snd = [{n.start + k: n for n in t.notes for k in range(n.dur)} for t in tr]
            held = 2 * d.grid // d.num; p5 = p8 = mv = h5 = cross = x4 = 0; total = d.nbars * d.grid
            for a, b in combinations(range(len(tr)), 2):
                A, B = snd[a], snd[b]
                for c in range(1, total):
                    x0, y0, x1, y1 = A.get(c - 1), B.get(c - 1), A.get(c), B.get(c)
                    if not (x0 and y0 and x1 and y1) or x0.pitch == x1.pitch or y0.pitch == y1.pitch: continue
                    mv += 1
                    i0, i1 = abs(x0.pitch - y0.pitch) % 12, abs(x1.pitch - y1.pitch) % 12
                    j0 = (x0.pitch - y0.pitch) % 12
                    if j0 == (x1.pitch - y1.pitch) % 12 == 7 and i0 != 7 and (x1.pitch - x0.pitch) * (y1.pitch - y0.pitch) > 0: x4 += 1
                    if i0 == i1 and i0 in (0, 7) and (x1.pitch - x0.pitch) * (y1.pitch - y0.pitch) > 0:
                        if min(c - x0.start, c - y0.start) >= held: h5 += 1
                        elif i0: p5 += 1
                        else: p8 += 1
            low = [n for t in tr[1:] for n in t.notes]
            rec.update(p5=p5, p8=p8, crossed4=x4, held=h5, moves=mv, low_off=sum(not d.on_beat(n.start) for n in low), low_n=len(low))
    except TimeoutError: rec["err"] = "timeout"
    except Exception as e: rec["err"] = type(e).__name__
    finally: signal.alarm(0)
    return rec

if __name__ == "__main__":
    jobs = [(s, r) for s in ("sacred", "dance", "chamber", "folk", "chiptune") for r in json.load(open(f"{ROOT}/{s}/manifest.json"))]
    with mp.Pool(8, maxtasksperchild=200) as pool, open("rates.jsonl", "w") as out:
        for i, rec in enumerate(pool.imap_unordered(one, jobs, chunksize=20)):
            out.write(json.dumps(rec) + "\n")
            if i % 3000 == 0: print(i, len(jobs), flush=True)
