"""Baton 2: build a blind packet. Takes pieces from sets/, plants one kind of change in most of them, transposes
every file by a random small interval, renames, and writes packet/ plus key.json. Deterministic for a given SEED.

Kinds
  none      untouched (still transposed and re-written by the same writer)
  parallel  one inner or bass note changed so two voices move in strict parallel 5ths or 8ves; chord unchanged
  leap      one bass or tenor note moved an octave so the line leaps more than an octave
  wrongnote two alto/tenor notes on the beat moved a tone to a non-chord pitch, no semitone clash, no parallel
  ending    final chord's bass moved off the tonic (down a third, or to another non-root), so the piece does not close
  hollow    the third taken out of phrase-end chords (the voice holding it moves to root or fifth)
  passing   improvement: eighth-note passing tones filling thirds in the lower voices, checked clean
"""
import sys, os, random, json, struct, hashlib, copy
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "work"))
from lib import *
from harm import key_of, pc_hist, chord, sounding, beats
from faults import faults
from cadence import phrase_ends

SEED = 20261205
PLAN = [("none", 9), ("parallel", 6), ("leap", 5), ("wrongnote", 6), ("ending", 5), ("hollow", 4), ("passing", 5)]
PAR_WANT = ['par5', 'par8', 'par5', 'par8', 'par5', 'par8']
OUT = os.path.join(os.path.dirname(__file__), "..", "blind-2", "files")

class P2(Piece):
    """A Piece built from another, with editable voices."""
    def __init__(self, src):
        self.__dict__.update(src.__dict__)
        self.voices = {v: [list(n) for n in src.voices[v]] for v in VOICES}
    def refresh(self):
        for v in VOICES: self.voices[v].sort()
        self.end = max(n[1] for v in self.voices.values() for n in v)

def strict(p):
    return sorted((f[0], f[1], f[2]) for f in faults(p) if f[0] in ("par5", "par8"))
def hard(p):
    """things a change must not add by accident"""
    return sorted((f[0], f[1], f[2]) for f in faults(p) if f[0] in ("par5", "par8", "crossing", "beatpar5", "beatpar8"))
def semis(p, t):
    ps = [x for x in sounding(p, t) if x is not None]
    return any((a - b) % 12 in (1, 11) for i, a in enumerate(ps) for b in ps[i + 1:])
def note_at(p, v, t):
    return next((n for n in p.voices[v] if n[0] == t), None)
def keyinfo(p):
    (c, tonic, mode), _ = key_of(pc_hist(p))
    scale = {(tonic + x) % 12 for x in ([0, 2, 4, 5, 7, 9, 11] if mode == "maj" else [0, 2, 3, 5, 7, 8, 10, 11])}
    return tonic, mode, scale
def interior_beats(p):
    """beats where all four voices attack a one-beat note, not a phrase end, not first or last chord"""
    unit = F(4, p.den); pe = set(phrase_ends(p)); out = []
    for t in beats(p)[1:-1]:
        ns = [note_at(p, v, t) for v in VOICES]
        if all(n is not None and n[1] - n[0] == unit for n in ns) and t not in pe: out.append(t)
    return out

def plant_parallel(p, rng):
    unit = F(4, p.den); base = strict(p); hb = hard(p); cands = []
    ib = interior_beats(p)
    for t0 in ib:
        t1 = t0 + unit
        if t1 not in ib and not all(note_at(p, v, t1) for v in VOICES): continue
        a, b = sounding(p, t0), sounding(p, t1)
        if None in a or None in b: continue
        pcs0 = {x % 12 for x in a}
        for i in range(4):
            d = b[i] - a[i]
            if d == 0 or abs(d) > 4: continue
            for j in range(1, 4):
                if j == i or (b[i] - b[j]) % 12 not in (0, 7): continue
                new = b[j] - d
                if new == a[j] or new % 12 not in pcs0: continue
                q = P2(p); note_at(q, VOICES[j], t0)[2] = new
                if {x % 12 for x in sounding(q, t0)} != pcs0 and ((b[i] - b[j]) % 12 == 0 or chord({x % 12 for x in sounding(q, t0)})[1] == 'other'): continue   # octaves: chord keeps all its tones; fifths: still a chord
                s2 = strict(q); h2 = hard(q)
                added = [x for x in s2 if x not in base]
                if len(added) != 1 or added[0][1] != t1 or any(x[0] == "crossing" for x in h2 if x not in hb): continue
                if abs(new - a[j]) > 5: continue
                cands.append((q, dict(at=p.loc(t1), voices=VOICES[i] + "+" + VOICES[j], what=added[0][0],
                                      changed=f"{VOICES[j]} {p.loc(t0)} {nn(a[j])}->{nn(new)}")))
    want = PAR_WANT.pop(0) if PAR_WANT else None
    pref = [c for c in cands if c[1]['what'] == want]
    return rng.choice(pref or cands) if cands else None

def plant_leap(p, rng):
    unit = F(4, p.den); hb = hard(p); cands = []
    for t in interior_beats(p):
        for v in ("bass", "tenor"):
            ns = p.voices[v]; k = next(i for i, n in enumerate(ns) if n[0] == t)
            if k == 0 or k == len(ns) - 1: continue
            for d in (-12, 12):
                new = ns[k][2] + d
                if max(abs(new - ns[k - 1][2]), abs(ns[k + 1][2] - new)) <= 12: continue
                if v == "bass" and new < 38: continue
                q = P2(p); note_at(q, v, t)[2] = new
                if hard(q) != hb: continue
                cands.append((q, dict(at=p.loc(t), voices=v, changed=f"{nn(ns[k][2])}->{nn(new)}",
                                      leap=max(abs(new - ns[k - 1][2]), abs(ns[k + 1][2] - new)))))
    return rng.choice(cands) if cands else None

def plant_wrongnote(p, rng, count=2):
    tonic, mode, scale = keyinfo(p); hb = hard(p); cands = []
    for t in interior_beats(p):
        a = sounding(p, t); pcs = {x % 12 for x in a}
        if chord(pcs)[1] == "other": continue
        for v in ("alto", "tenor"):
            j = VOICES.index(v)
            for d in (-2, 2):
                new = a[j] + d
                if new % 12 in pcs or new % 12 not in scale: continue
                q = P2(p); note_at(q, v, t)[2] = new
                b = sounding(q, t)
                if chord({x % 12 for x in b})[1] != "other" or semis(q, t) or hard(q) != hb: continue
                if not any((new - x) % 12 in (2, 10) for k, x in enumerate(b) if k != j): continue
                cands.append((t, v, new, a[j]))
    rng.shuffle(cands); q = P2(p); done = []
    for t, v, new, old in cands:
        if any(abs(t - u) < 2 * p.bar for u, _ in done): continue
        note_at(q, v, t)[2] = new
        if hard(q) != hb: note_at(q, v, t)[2] = old; continue
        done.append((t, f"{v} {p.loc(t)} {nn(old)}->{nn(new)}"))
        if len(done) == count: break
    return (q, dict(changed=[d for _, d in sorted(done)])) if len(done) == count else None

def plant_ending(p, rng):
    tonic, mode, scale = keyinfo(p); hb = hard(p)
    t = max(n[0] for n in p.voices["bass"]); a = sounding(p, t)
    r, qual = chord({x % 12 for x in a})
    if None in a or r != tonic or a[3] % 12 != tonic: return None
    third = 4 if qual.startswith("M") else 3
    for d, label in ((-(7 - third) + 4 if False else -3 if third == 4 else -4, "bass to the sixth degree (chord becomes a seventh chord on vi)"),
                     (5, "bass to the fourth degree"), (-7, "bass to the fourth degree"), (2, "bass to the second degree"), (-2, "bass to the flat seventh")):
        new = a[3] + d
        if new < 38 or new >= a[2]: continue
        q = P2(p); note_at(q, "bass", t)[2] = new
        if hard(q) != hb or semis(q, t): continue
        return q, dict(at=p.loc(t), changed=f"bass {nn(a[3])}->{nn(new)}", what=label)
    return None

def plant_hollow(p, rng):
    hb = hard(p); q = P2(p); done = []
    for t in phrase_ends(p):
        a = sounding(q, t)
        if None in a: continue
        r, qual = chord({x % 12 for x in a})
        if qual not in ("M", "m", "M(no5)", "m(no5)"): continue
        holders = [j for j in range(4) if (a[j] - r) % 12 in (3, 4)]
        if len(holders) != 1 or holders[0] in (0, 3): continue
        j = holders[0]; n = note_at(q, VOICES[j], t)
        if n is None: continue
        old = n[2]
        for d in sorted(range(-5, 6), key=abs):
            new = old + d
            if (new - r) % 12 not in (0, 7) or not (a[j + 1] < new < a[j - 1]): continue
            n[2] = new
            if hard(q) == hb: done.append(f"{VOICES[j]} {p.loc(t)} {nn(old)}->{nn(new)}"); break
            n[2] = old
    return (q, dict(changed=done)) if len(done) >= 2 else None

def plant_passing(p, rng, want=4):
    tonic, mode, scale = keyinfo(p); unit = F(4, p.den); hb = hard(p); cands = []
    for v in ("alto", "tenor", "bass"):
        ns = p.voices[v]
        for x, y in zip(ns, ns[1:]):
            if x[1] != y[0] or x[1] - x[0] != unit or (x[0] / unit).denominator != 1 or abs(y[2] - x[2]) not in (3, 4): continue
            mids = [m for m in range(min(x[2], y[2]) + 1, max(x[2], y[2])) if m % 12 in scale]
            if len(mids) == 1: cands.append((x[0], v, mids[0]))
    rng.shuffle(cands); q = P2(p); done = []
    for t, v, mid in cands:
        if any(abs(t - u) < unit * 3 for u, _ in done): continue
        n = note_at(q, v, t); half = t + unit / 2
        n[1] = half; q.voices[v].append([half, t + unit, mid, 90]); q.refresh()
        bad = hard(q) != hb or semis(q, half)
        s = [x for x in sounding(q, half) if x is not None]
        bad = bad or any((a - b) % 12 == 6 for i, a in enumerate(s) for b in s[i + 1:]) and False
        if bad:
            q.voices[v].remove([half, t + unit, mid, 90]); note_at(q, v, t)[1] = t + unit; q.refresh(); continue
        done.append((t, f"{v} {p.loc(half)} +{nn(mid)}"))
        if len(done) == want: break
    return (q, dict(changed=[d for _, d in sorted(done)])) if len(done) >= 3 else None

PLANT = dict(parallel=plant_parallel, leap=plant_leap, wrongnote=plant_wrongnote, ending=plant_ending, hollow=plant_hollow, passing=plant_passing)
ELIGIBLE = dict(parallel=lambda p: not strict(p), leap=lambda p: True, wrongnote=lambda p: True,
                ending=lambda p: p.set != "X", hollow=lambda p: p.set != "X", passing=lambda p: p.set in "WY", none=lambda p: True)

def vlq(n):
    out = [n & 0x7F]; n >>= 7
    while n: out.append(0x80 | (n & 0x7F)); n >>= 7
    return bytes(reversed(out))
def write_midi(p, shift, path):
    def chunk(ev):
        ev.sort(key=lambda e: (e[0], e[1])); t = 0; b = b""
        for tick, _, data in ev: b += vlq(tick - t) + data; t = tick
        b += b"\x00\xff\x2f\x00"
        return b"MTrk" + struct.pack(">I", len(b)) + b
    den_pow = {1: 0, 2: 1, 4: 2, 8: 3}[p.den]
    out = b"MThd" + struct.pack(">IHHH", 6, 1, 5, 480)
    out += chunk([(0, 0, b"\xff\x51\x03" + (789474).to_bytes(3, "big")), (0, 1, b"\xff\x58\x04" + bytes([p.num, den_pow, 24, 8]))])
    for c, v in enumerate(VOICES):
        ev = [(0, 0, b"\xff\x03" + bytes([len(v)]) + v.encode()), (0, 1, bytes([0xC0 | c, 19]))]
        for s, e, pi, _ in p.voices[v]:
            ev.append((int(s * 480), 3, bytes([0x90 | c, pi + shift, 90]))); ev.append((int(e * 480), 2, bytes([0x80 | c, pi + shift, 0])))
        out += chunk(ev)
    open(path, "wb").write(out)

def main():
    rng = random.Random(SEED)
    D = load(); pool = [p for s in SETS for p in D[s]]; rng.shuffle(pool)
    used = set(); key = {}; os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    # hardest-to-place kinds first; each source piece used once
    order = sorted(PLAN, key=lambda kn: ["hollow", "ending", "passing", "parallel", "wrongnote", "leap", "none"].index(kn[0]))
    setcount = {}
    for kind, n in order:
        got = 0
        # spread sources: prefer the set least used so far for this kind
        for p in sorted(pool, key=lambda p: 0):
            if got == n: break
            if id(p) in used or not ELIGIBLE[kind](p): continue
            if sum(1 for k in key.values() if k["kind"] == kind and k["source"].startswith(p.set)) >= (n if kind == 'passing' else 2 if kind == 'hollow' else (n + 2) // 3 + (kind == "none")): continue
            res = (P2(p), {}) if kind == "none" else PLANT[kind](P2(p), rng)
            if res is None: continue
            q, detail = res; used.add(id(p)); got += 1
            name = "%08x" % rng.getrandbits(32); shift = rng.choice([-2, -1, 0, 1, 2])
            if min(n_[2] for n_ in q.voices["bass"]) + shift < 36: shift = abs(shift)
            write_midi(q, shift, os.path.join(OUT, name + ".mid"))
            key[name] = dict(kind=kind, source=f"{p.set}/{p.name}", transposed=shift, detail=detail)
        if got < n: print("SHORT", kind, got, n)
    key = dict(sorted(key.items()))
    json.dump(key, open(os.path.join(os.path.dirname(__file__), "key.json"), "w"), indent=1, default=str)
    print(len(key), "files")
    for k, v in key.items(): print(k, v["kind"], v["source"], v["transposed"], v["detail"])

if __name__ == "__main__":
    main()
