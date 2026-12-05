"""Baton 4: a packet of PAIRS. Each pair is an original and one altered copy (or two identical copies), both
transposed alike, in shuffled order as <id>a.mid / <id>b.mid. Deterministic for SEED.
Writes blind-4/pairs/ and work4/key.json. Sources: work3/src (61 pieces).

Kinds carried over from packets 2 and 3: parallel, leap, hollow, endbass, deceptive, wrongnote, slip (faults);
passing, repair, suspension (improvements). New here:
  flatrepair  a native strict parallel removed the lazy way: the offending lower voice repeats its previous note.
              One fault fewer, one line flatter. Labelled "trade".
  swap        fault: alto and tenor exchange their notes for one bar (same chords, voices crossed, lines broken)
  neutral     one inner note moved to another tone of the same chord with every fault count unchanged. Labelled "neither".
  same        the two files are identical
"""
import sys, os, random, json, glob
HERE = os.path.dirname(__file__)
for d in ("work", "work2", "work3"): sys.path.insert(0, os.path.join(HERE, "..", d))
from lib import *
from harm import chord, sounding, beats
from faults import faults
from collections import Counter
import plant as P2m, plant3 as P3
from plant import P2, strict, hard, note_at, interior_beats, write_midi
from plant3 import soft

SEED = 20261207
PLAN = [("same", 6), ("parallel", 3), ("leap", 2), ("hollow", 3), ("endbass", 2), ("deceptive", 3), ("wrongnote", 4), ("slip", 3),
        ("passing", 4), ("repair", 4), ("suspension", 3), ("flatrepair", 3), ("swap", 3), ("neutral", 3)]
BETTER = dict(same="neither", neutral="neither", flatrepair="trade", passing="altered", repair="altered", suspension="altered")
OUT = os.path.join(HERE, "..", "blind-4", "pairs")

def plant_flatrepair(p, rng):
    base = strict(p)
    if not base: return None
    q = P2(p); done = []
    for kind, t1, pair in base:
        if (kind, t1, pair) not in strict(q): continue
        t0 = max(t for t in q.onsets() if t < t1); a = sounding(q, t0); cur = strict(q); ch = hard(q)
        for j in (1, 2, 3):
            n = note_at(q, VOICES[j], t1)
            if n is None or VOICES[j][0] not in pair or a[j] is None or a[j] == n[2]: continue
            old = n[2]; n[2] = a[j]
            b = sounding(q, t1)
            if None not in b and chord({x % 12 for x in b})[1] != "other" and len(strict(q)) < len(cur) and all(x in ch for x in hard(q)):
                done.append(f"{VOICES[j]} {p.loc(t1)} {nn(old)}->{nn(a[j])} (repeats the note before; removes {kind} {pair})"); break
            n[2] = old
    return (q, dict(changed=done, strict_before=len(base), strict_after=len(strict(q)))) if done else None

def plant_swap(p, rng):
    nb = int(p.end // p.bar); cands = []
    for b in range(1, nb - 1):
        t0 = b * p.bar
        A = [n for n in p.voices["alto"] if t0 <= n[0] < t0 + p.bar]; T = [n for n in p.voices["tenor"] if t0 <= n[0] < t0 + p.bar]
        if len(A) < 3 or [(n[0], n[1]) for n in A] != [(n[0], n[1]) for n in T] or any(x[2] <= y[2] for x, y in zip(A, T)): continue
        if A[-1][1] > t0 + p.bar: continue
        cands.append(b)
    if not cands: return None
    b = rng.choice(cands); q = P2(p); t0 = b * p.bar
    A = [n for n in q.voices["alto"] if t0 <= n[0] < t0 + p.bar]; T = [n for n in q.voices["tenor"] if t0 <= n[0] < t0 + p.bar]
    for x, y in zip(A, T): x[2], y[2] = y[2], x[2]
    return q, dict(at=f"bar {b + 1}", what="alto and tenor exchange their notes for the bar")

def plant_neutral(p, rng):
    base = Counter(f[0] for f in faults(p)); sb = soft(p); cands = []
    for t in interior_beats(p):
        a = sounding(p, t); pcs = {x % 12 for x in a}
        for v in ("alto", "tenor"):
            j = VOICES.index(v); ns = p.voices[v]; k = next(i for i, n in enumerate(ns) if n[0] == t)
            for d in range(-5, 6):
                new = a[j] + d
                if d == 0 or new % 12 not in pcs: continue
                if any(abs(ns[m][2] - new) > 5 for m in (k - 1, k + 1) if 0 <= m < len(ns)): continue
                q = P2(p); note_at(q, v, t)[2] = new
                if {x % 12 for x in sounding(q, t)} != pcs or Counter(f[0] for f in faults(q)) != base or soft(q) != sb: continue
                cands.append((q, dict(changed=f"{v} {p.loc(t)} {nn(a[j])}->{nn(new)}")))
    return rng.choice(cands) if cands else None

PLANT = dict(P3.PLANT, flatrepair=plant_flatrepair, swap=plant_swap, neutral=plant_neutral)
ELIGIBLE = dict(parallel=lambda p: not strict(p), passing=lambda p: p.set in ("plain", "hint", "both"))

def main():
    rng = random.Random(SEED)
    pool = [Piece(f) for f in sorted(glob.glob(os.path.join(HERE, "..", "work3", "src", "*", "*.mid")))]
    rng.shuffle(pool)
    P2m.PAR_WANT[:] = ["par5", "par8", "par5"]
    used = set(); key = {}; os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    order = ["flatrepair", "repair", "suspension", "deceptive", "hollow", "endbass", "swap", "passing", "slip", "parallel", "wrongnote", "neutral", "leap", "same"]
    plan = dict(PLAN)
    for kind in order:
        n = plan[kind]; got = 0
        for p in pool:
            if got == n: break
            if id(p) in used or not ELIGIBLE.get(kind, lambda p: True)(p): continue
            if sum(1 for k in key.values() if k["kind"] == kind and k["group"] == p.set) >= (3 if kind == "same" else 2): continue
            res = (P2(p), {}) if kind == "same" else PLANT[kind](P2(p), rng)
            if res is None: continue
            q, detail = res; used.add(id(p)); got += 1
            name = "%06x" % rng.getrandbits(24); shift = rng.choice([-2, -1, 0, 1, 2])
            if min(x[2] for x in q.voices["bass"] + p.voices["bass"]) + shift < 36: shift = abs(shift)
            orig = rng.choice("ab"); alt = "b" if orig == "a" else "a"
            write_midi(P2(p), shift, os.path.join(OUT, f"{name}{orig}.mid")); write_midi(q, shift, os.path.join(OUT, f"{name}{alt}.mid"))
            better = BETTER.get(kind, "original")
            key[name] = dict(kind=kind, original=orig, altered=alt if kind != "same" else None,
                             better_file={"original": orig, "altered": alt}.get(better, better),
                             group=p.set, source=p.name, transposed=shift, detail=detail)
        if got < n: print("SHORT", kind, got, n)
    key = dict(sorted(key.items()))
    json.dump(key, open(os.path.join(HERE, "key.json"), "w"), indent=1, default=str)
    print(len(key), "pairs")
    for k, v in sorted(key.items(), key=lambda x: x[1]["kind"]): print(k, v["kind"], "orig=" + v["original"], "better=" + v["better_file"], v["group"], v["source"], v["detail"])

if __name__ == "__main__":
    main()
