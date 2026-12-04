"""Round 2: versions of a chorale that differ only in how much the lower three voices move.

    minus    each lower voice keeps one note per beat: the note on the beat, held for the whole beat.
             (If that note clashes with the other voices and a later note in the beat does not, the
             later note is kept instead, so a suspension keeps its resolution and not its clash.)
    written  as the composer or the model wrote it
    plus     a stepwise passing note, half a beat long, is inserted wherever a lower voice moves by a
             third from one beat to the next (never against a phrase-end hold, never a semitone
             against the tune, never where it would add a parallel fifth or octave)

The soprano is never touched. Run from the repo root:
    python3 listening/round2/make_versions.py            # tables
    python3 listening/round2/make_versions.py --write    # also write the chosen versions as .mx
Bach excerpts need the converted corpus (bench/human.py) under BACH_DIR and music21 for the fermatas.
"""
import copy, glob, json, os, sys
sys.path.insert(0, "."); import mxart

V = ["soprano", "alto", "tenor", "bass"]; LOWER = V[1:]
KEYS = dict(zip([f"c{i:02d}" for i in range(1, 17)] + [f"d{i:02d}" for i in range(1, 17)],
                ["C major", "A minor", "G major", "E minor", "D major", "B minor", "F major", "D minor", "Bb major", "G minor",
                 "Eb major", "C minor", "A major", "F# minor", "E major", "F minor"] * 2))
HEARD = {"c01", "c03", "c04", "c05", "c06", "c07", "c09", "c10"}      # round 1
BROKEN = {"c13"}                                                     # soprano enters nine bars late
CAP = 0.25
BACH_DIR = os.environ.get("BACH_DIR", "/home/user/mxbench/human")

def parse(text, name, key):
    grid = int(next(l for l in text.split("\n") if l.startswith("grid ")).split()[1])
    d = mxart.parse(text.replace(f"grid {grid}\n", f"grid {grid}\nkey {key}\n@voices {' '.join(V)}\n", 1), name)
    assert not d.errors, d.errors[:2]
    return d
def load(path, key):
    data = open(path, "rb").read()
    ts = mxart.read_midi(data)["timesigs"]; grid = ts[0][1] * 16 // ts[0][2]
    return parse(mxart.from_midi(data, grid)[0], os.path.basename(path), key)
def text_of(d):
    text, _ = mxart.from_midi(mxart.to_midi(d), d.grid)
    return text.replace(f"grid {d.grid}\n", f"grid {d.grid}\nkey {d.key[2]} {d.key[1]}\n@voices {' '.join(V)}\n", 1)
def track(d, name): return next(t for t in d.tracks if t.name == name)
def cpb(d): return d.grid // d.num
def parallels(d): return [w for w in mxart.part_writing(d, V) if w.startswith("W_PARALLEL") and "held" not in w]
def offbeat(d):
    att = [n for name in LOWER for n in track(d, name).notes]
    return sum(n.start % cpb(d) != 0 for n in att), len(att)
def sounding(d, name, cell):
    return next((n for n in track(d, name).notes if n.start <= cell < n.start + n.dur), None)

def minus(doc):
    """One note per beat in each lower voice. Returns (doc, how many times a later note was kept instead of the beat's first)."""
    d = copy.deepcopy(doc); c = cpb(d); total = d.nbars * d.grid; promoted = 0
    at = {v: {} for v in V}
    for v in V:
        for n in track(doc, v).notes:
            for k in range(n.dur): at[v][n.start + k] = n
    def clash(p, cell, voice):
        bass = at["bass"].get(cell)
        for o in V:
            q = at[o].get(cell)
            if o != voice and q is not None and (p - q.pitch) % 12 in (1, 2, 6, 10, 11): return True
        return voice != "bass" and bass is not None and (p - bass.pitch) % 12 == 5
    for v in LOWER:
        beats = []                                    # per beat: (pitch or None, attack?)
        prev = None
        for b in range(0, total, c):
            first = at[v].get(b)
            inside = sorted({id(n): n for k in range(b + 1, b + c) if (n := at[v].get(k)) is not None and n.start > b}.values(), key=lambda n: n.start)
            keep, attack = first, first is not None and first.start == b
            if first is not None and inside and clash(first.pitch, b, v):
                good = [n for n in inside if not clash(n.pitch, n.start, v)]
                if good: keep, attack, promoted = good[0], True, promoted + 1
            pitch = keep.pitch if keep is not None else None
            if pitch is not None and pitch != prev: attack = True
            beats.append((pitch, attack)); prev = pitch
        notes = []
        for i, (pitch, attack) in enumerate(beats):
            if pitch is None: continue
            if attack or not notes or notes[-1].start + notes[-1].dur != i * c: notes.append(mxart.Note(i * c, c, pitch, False, 0, 0, 0))
            else: notes[-1].dur += c
        track(d, v).notes = notes
    return d, promoted

def plus(doc):
    d = copy.deepcopy(doc); c = cpb(d); half = c // 2; added = []
    cands = []
    for vi, name in enumerate(LOWER):
        ns = sorted(track(d, name).notes, key=lambda n: n.start)
        for a, b in zip(ns, ns[1:]):
            if a.start + a.dur == b.start and b.start % c == 0 and a.dur >= c and abs(b.pitch - a.pitch) in (3, 4):
                between = [p for p in range(min(a.pitch, b.pitch) + 1, max(a.pitch, b.pitch)) if d.in_key(p)]
                if len(between) == 1: cands.append((b.start - half, vi, name, a, between[0]))
    for t, vi, name, a, p in sorted(cands, key=lambda x: (x[0], x[1])):
        n_off, n_all = offbeat(d)
        if n_off / n_all >= CAP: break
        sop = sounding(d, "soprano", t)
        if sop is None or sop.dur >= 2 * c: continue
        if (p - sop.pitch) % 12 in (1, 11): continue
        if any(tt == t and (p - pp) % 12 not in (3, 4, 8, 9) for tt, pp in added): continue
        before = len(parallels(d))
        a.dur -= half
        new = mxart.Note(t, half, p, False, 0, 0, 0); track(d, name).notes.append(new)
        if len(parallels(d)) > before: track(d, name).notes.remove(new); a.dur += half
        else: added.append((t, p))
    return d

def bach_excerpt(stem, meta):
    """Up to the fermata nearest eight bars after the first note, with the pickup moved to time zero."""
    from music21 import corpus, converter, expressions
    w = load(f"{BACH_DIR}/chorale/{stem}.mid", f"{meta['key']} {meta['mode']}")
    c = cpb(w); pad = int(round(meta["pickup"] * c))
    path = next(str(p) for p in corpus.getComposer("bach") if os.path.basename(str(p)).split(".")[0] == stem)
    sop = converter.parse(path).parts[0]
    ends = sorted({int(round((float(n.getOffsetInHierarchy(sop)) + float(n.duration.quarterLength)) * c)) for n in sop.recurse().notes
                   if any(isinstance(e, expressions.Fermata) for e in n.expressions)})
    target = 8 * w.grid
    ends = [e for e in ends if 6 * w.grid <= e <= 10 * w.grid]
    if not ends: return None
    cut = min(ends, key=lambda e: abs(e - target))            # cells after the first note
    d = copy.deepcopy(w)
    for t in d.tracks:
        out = []
        for n in t.notes:
            s = n.start - pad
            if s < 0 or s >= cut: continue
            n.start = s; n.dur = min(n.dur, cut - s); out.append(n)
        t.notes = out
    return parse(text_of(d), stem, f"{meta['key']} {meta['mode']}")

def table(rows, title):
    print(f"\n{title}\n{'':<8}{'key':<10}{'bars':>5}   lower-voice attacks off the beat: minus / written / plus     mid-phrase parallels m/w/p   later note kept")
    for r in rows:
        (mo, ma), (wo, wa), (po, pa) = r["off"]
        print(f"{r['stem']:<8}{r['key']:<10}{r['bars']:>5}   {mo:>2}/{ma:<3} ({mo / ma:4.0%})   {wo:>2}/{wa:<3} ({wo / wa:4.0%})   {po:>2}/{pa:<3} ({po / pa:4.0%})        {str(r['par']):<14}{r['promoted']:>3}   {r.get('use', '')}")

if __name__ == "__main__":
    model = []
    for path in sorted(glob.glob("bench/model/chorale/c*.mid") + glob.glob("bench/model/chorale_hint/d*.mid")):
        stem = os.path.basename(path)[:-4]
        if stem in HEARD or stem in BROKEN: continue
        w = load(path, KEYS[stem]); (m, prom), p = minus(w), plus(w)
        model.append(dict(stem=stem, key=KEYS[stem], bars=w.nbars, w=w, m=m, p=p, promoted=prom,
                          off=[offbeat(x) for x in (m, w, p)], par=[len(parallels(x)) for x in (m, w, p)]))
    # A: written against minus. No version may have a mid-phrase parallel; take the five with the most motion to lose.
    A = sorted([r for r in model if r["par"][:2] == [0, 0] and r["promoted"] == 0], key=lambda r: (-r["off"][1][0], r["stem"]))[:5]
    for r in A: r["use"] = "A: written vs minus"
    # C: plus against written, from chorales not used in A; take the three that gain the most.
    C = sorted([r for r in model if r not in A and r["par"][1:] == [0, 0]], key=lambda r: (-(r["off"][2][0] - r["off"][1][0]), r["stem"]))[:3]
    for r in C: r["use"] = "C: plus vs written"
    table(model, "Model chorales not heard in round 1")
    bach = []
    if os.path.exists(f"{BACH_DIR}/meta.json"):
        meta = json.load(open(f"{BACH_DIR}/meta.json"))
        for k in sorted(meta):
            if not k.startswith("chorale/") or (meta[k]["num"], meta[k]["den"]) != (4, 4): continue
            stem = k.split("/")[1][:-4]
            w = bach_excerpt(stem, meta[k])
            if w is None: continue
            m, prom = minus(w)
            bach.append(dict(stem=stem, key=f"{meta[k]['key']} {meta[k]['mode']}", bars=w.nbars, w=w, m=m, p=w, promoted=prom,
                             off=[offbeat(x) for x in (m, w, w)], par=[len(parallels(x)) for x in (m, w, w)]))
        # B: Bach written against minus. Removing motion must not add a parallel; take the five that lose the most.
        B = sorted([r for r in bach if r["par"][0] <= r["par"][1] and r["bars"] <= 10], key=lambda r: (-r["off"][1][0] / r["off"][1][1], r["stem"]))[:5]
        for r in B: r["use"] = "B: written vs minus"
        table(bach, "Bach chorales, opening excerpt")
    else: B = []
    print("\nA:", [r["stem"] for r in A], " B:", [r["stem"] for r in B], " C:", [r["stem"] for r in C])
    if "--write" in sys.argv:
        os.makedirs("listening/round2/versions", exist_ok=True)
        for group, tags in ((A, ("minus", "written")), (B, ("minus", "written")), (C, ("written", "plus"))):
            for r in group:
                for tag in tags:
                    open(f"listening/round2/versions/{r['stem']}-{tag}.mx", "w").write(text_of({"minus": r["m"], "written": r["w"], "plus": r["p"]}[tag]))
        json.dump({"A": [r["stem"] for r in A], "B": [r["stem"] for r in B], "C": [r["stem"] for r in C],
                   "stats": {r["stem"]: {"off": r["off"], "parallels": r["par"], "later_note_kept": r["promoted"], "bars": r["bars"], "key": r["key"]} for r in A + B + C}},
                  open("listening/round2/versions/chosen.json", "w"), indent=1)
