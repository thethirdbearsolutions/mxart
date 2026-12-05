"""Baton 3: a second blind packet, on pieces the first reader has not been tested on.
Deterministic for SEED. Writes blind-3/files/*.mid and work3/key.json.

Kinds (faults)
  parallel   as in packet 2: one note changed to make strict parallel 5ths/8ves
  leap       as in packet 2: one bass/tenor note an octave off, leap > 12
  hollow     as in packet 2: third removed from phrase-end chords
  endbass    as in packet 2: final bass moved off the root (final chord no longer a triad on its bass)
  deceptive  NEW: final chord replaced by a complete root-position triad a third below (vi / VI)
  wrongnote  as in packet 2: two inner notes on the beat moved a tone to a non-chord pitch
  slip       NEW: alto or tenor an eighth late for one whole bar
Kinds (improvements)
  passing    as in packet 2: passing eighths filling thirds, checked clean
  repair     NEW: a native strict parallel removed by changing one lower-voice note to another chord tone
  suspension NEW: a prepared 4-3 suspension put on phrase-end chords (the voice with the third holds the step above for a beat)
"""
import sys, os, random, json, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "work")); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "work2"))
from lib import *
from harm import key_of, pc_hist, chord, sounding, beats
from faults import faults
from cadence import phrase_ends
import plant as P2m
from plant import P2, strict, hard, semis, note_at, keyinfo, interior_beats, write_midi

SEED = 20261206
PLAN = [("none", 22), ("parallel", 3), ("leap", 2), ("hollow", 4), ("endbass", 3), ("deceptive", 3), ("wrongnote", 3), ("slip", 3),
        ("passing", 4), ("repair", 4), ("suspension", 4)]
HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "blind-3", "files")
SOFT = ("par5", "par8", "crossing", "beatpar5", "beatpar8", "direct5", "direct8", "doubled-LT", "anti5", "anti8", "overlap", "spacing>8ve")
def soft(p): return sorted((f[0], f[1], f[2]) for f in faults(p) if f[0] in SOFT)

def final_chord(p):
    t = max(n[0] for n in p.voices["bass"]); a = sounding(p, t)
    if None in a or not all(note_at(p, v, t) for v in VOICES): return None
    r, q = chord({x % 12 for x in a})
    if r is None or a[3] % 12 != r or q not in ("M", "m", "M(no5)", "m(no5)"): return None
    return t, a, r, q

def plant_deceptive(p, rng):
    fc = final_chord(p)
    if not fc: return None
    t, a, r, q = fc; hb = hard(p)
    major = q.startswith("M"); down = 3 if major else 4; nr = (r - down) % 12
    tones = {nr, r, (r + (4 if major else 3)) % 12}
    q2 = P2(p); note_at(q2, "bass", t)[2] = a[3] - down; ch = [f"bass {nn(a[3])}->{nn(a[3] - down)}"]
    if a[3] - down < 38: return None
    # every upper voice not on a tone of the new chord moves to the nearest one that keeps the order
    for j in (2, 1):
        if a[j] % 12 in tones: continue
        for d in sorted(range(-4, 5), key=abs):
            if (a[j] + d) % 12 in tones: note_at(q2, VOICES[j], t)[2] = a[j] + d; ch.append(f"{VOICES[j]} {nn(a[j])}->{nn(a[j] + d)}"); break
    b = sounding(q2, t)
    if a[0] % 12 not in tones or {x % 12 for x in b} != tones or b[3] % 12 != nr: 
        # chord incomplete: move a doubled inner voice onto the missing tone
        miss = tones - {x % 12 for x in b}
        for j in (2, 1):
            if not miss: break
            if [x % 12 for x in b].count(b[j] % 12) > 1:
                for d in sorted(range(-5, 6), key=abs):
                    if (b[j] + d) % 12 in miss:
                        note_at(q2, VOICES[j], t)[2] = b[j] + d; ch.append(f"{VOICES[j]} ->{nn(b[j] + d)}"); break
                b = sounding(q2, t); miss = tones - {x % 12 for x in b}
    b = sounding(q2, t)
    if {x % 12 for x in b} != tones or b[3] % 12 != nr or not (b[0] > b[1] > b[2] > b[3]) or hard(q2) != hb: return None
    return q2, dict(at=p.loc(t), changed=ch, what="final chord is now a complete root-position triad a third below the tonic")

def plant_endbass(p, rng):
    if not final_chord(p): return None
    return P2m.plant_ending(p, rng)

def plant_slip(p, rng):
    unit = F(4, p.den); nb = int(p.end // p.bar); cands = []
    for v in ("alto", "tenor"):
        for b in range(1, nb - 1):
            t0 = b * p.bar
            ns = [n for n in p.voices[v] if t0 <= n[0] < t0 + p.bar]
            prev = next((n for n in p.voices[v] if n[1] == t0), None)
            if prev is None or len(ns) != p.num or any(n[1] - n[0] != unit for n in ns) or len({n[2] for n in ns}) < 3: continue
            cands.append((v, b))
    if not cands: return None
    v, b = rng.choice(cands); q = P2(p); t0 = b * p.bar; h = unit / 2
    ns = [n for n in q.voices[v] if t0 <= n[0] < t0 + p.bar]; prev = next(n for n in q.voices[v] if n[1] == t0)
    prev[1] += h
    for n in ns: n[0] += h; n[1] += h
    ns[-1][1] -= h
    q.refresh()
    return q, dict(at=f"bar {b + 1}", voices=v, what="every note of the bar an eighth late", new_strict_parallels=len(strict(q)) - len(strict(p)))

def plant_repair(p, rng):
    base = strict(p); sb = soft(p)
    if not base: return None
    q = P2(p); done = []
    for kind, t1, pair in base:
        if (kind, t1, pair) not in strict(q): continue
        t0 = max(t for t in q.onsets() if t < t1); cur = strict(q); cs = soft(q); best = None
        for t in (t0, t1):
            a = sounding(q, t); pcs = {x % 12 for x in a if x is not None}
            if None in a: continue
            for j in (1, 2, 3):
                n = note_at(q, VOICES[j], t)
                if n is None or VOICES[j][0] not in pair: continue
                old = n[2]
                for d in sorted(range(-7, 8), key=abs):
                    new = old + d
                    if d == 0 or new % 12 not in pcs: continue
                    n[2] = new
                    s2 = strict(q); f2 = soft(q)
                    ok = {x % 12 for x in sounding(q, t)} == pcs and len(s2) < len(cur) and all(x in cs for x in f2)
                    # melodic sanity: no leap over a sixth into or out of the new note
                    seq = q.voices[VOICES[j]]; k = seq.index(n)
                    ok = ok and all(abs(seq[m][2] - new) <= 9 for m in (k - 1, k + 1) if 0 <= m < len(seq))
                    n[2] = old
                    if ok and (best is None or abs(d) < abs(best[2])): best = (t, j, d)
        if best:
            t, j, d = best; n = note_at(q, VOICES[j], t); done.append(f"{VOICES[j]} {p.loc(t)} {nn(n[2])}->{nn(n[2] + d)} (removes {kind} {pair} at {p.loc(t1)})"); n[2] += d
    return (q, dict(changed=done, strict_before=len(base), strict_after=len(strict(q)))) if done else None

def plant_suspension(p, rng):
    unit = F(4, p.den); hb = hard(p); q = P2(p); done = []
    for t in phrase_ends(p):
        a = sounding(q, t)
        if None in a: continue
        r, qual = chord({x % 12 for x in a})
        if qual not in ("M", "m") or a[3] % 12 != r: continue
        holders = [j for j in range(4) if (a[j] - r) % 12 in (3, 4)]
        if len(holders) != 1 or holders[0] not in (1, 2): continue
        v = VOICES[holders[0]]; n = note_at(q, v, t)
        prev = next((m for m in q.voices[v] if m[1] == t), None)
        if n is None or prev is None or n[1] - n[0] < 2 * unit or prev[2] - n[2] not in (1, 2) or (prev[2] - r) % 12 != 5: continue
        prev[1] += unit; n[0] += unit
        if hard(q) != hb: prev[1] -= unit; n[0] -= unit; continue
        done.append(f"{v} {p.loc(t)} holds {nn(prev[2])} one beat, then {nn(n[2])}")
    return (q, dict(changed=done)) if done else None

PLANT = dict(parallel=P2m.plant_parallel, leap=P2m.plant_leap, wrongnote=P2m.plant_wrongnote, hollow=P2m.plant_hollow, passing=P2m.plant_passing,
             endbass=plant_endbass, deceptive=plant_deceptive, slip=plant_slip, repair=plant_repair, suspension=plant_suspension)
ELIGIBLE = dict(parallel=lambda p: not strict(p), passing=lambda p: p.set in ("plain", "hint", "both"))

def main():
    rng = random.Random(SEED)
    pool = []
    for f in sorted(glob.glob(os.path.join(HERE, "src", "*", "*.mid"))):
        p = Piece(f); pool.append(p)
    rng.shuffle(pool)
    P2m.PAR_WANT[:] = ["par5", "par8", "par5"]
    used = set(); key = {}; os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    order = ["suspension", "repair", "deceptive", "hollow", "endbass", "passing", "slip", "parallel", "wrongnote", "leap", "none"]
    plan = dict(PLAN)
    for kind in order:
        n = plan[kind]; got = 0
        for p in pool:
            if got == n: break
            if id(p) in used or not ELIGIBLE.get(kind, lambda p: True)(p): continue
            same = sum(1 for k in key.values() if k["kind"] == kind and k["group"] == p.set)
            if same >= (9 if kind == "none" and p.set == "bach" else 5 if kind == "none" else 2): continue
            res = (P2(p), {}) if kind == "none" else PLANT[kind](P2(p), rng)
            if res is None: continue
            q, detail = res; used.add(id(p)); got += 1
            name = "%08x" % rng.getrandbits(32); shift = rng.choice([-2, -1, 0, 1, 2])
            if min(x[2] for x in q.voices["bass"]) + shift < 36: shift = abs(shift)
            write_midi(q, shift, os.path.join(OUT, name + ".mid"))
            key[name] = dict(kind=kind, group=p.set, source=p.name, transposed=shift, detail=detail)
        if got < n: print("SHORT", kind, got, n)
    key = dict(sorted(key.items()))
    json.dump(key, open(os.path.join(HERE, "key.json"), "w"), indent=1, default=str)
    print(len(key), "files")
    for k, v in sorted(key.items(), key=lambda x: x[1]["kind"]): print(k, v["kind"], v["group"], v["source"], v["transposed"], v["detail"])

if __name__ == "__main__":
    main()
