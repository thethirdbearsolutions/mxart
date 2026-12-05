"""Score the two repair arms. Run from the repo root: python3 bench/repair-keep-motion/score.py DIR"""
import glob, os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "."); sys.path.insert(0, "listening/round2")
import mxart, make_versions as mv
from collections import Counter
from music21 import voiceLeading, note
D = sys.argv[1]
def load(p):
    d = mxart.parse(open(p).read(), p)
    return None if d.errors or sorted(t.name for t in d.tracks) != sorted(mv.V) else d
def m21(d):
    by = {v: {n.start: n for n in mv.track(d, v).notes} for v in mv.V}
    snd = {v: {n.start + k: n for n in mv.track(d, v).notes for k in range(n.dur)} for v in mv.V}
    held = 2 * d.grid // d.num; c = 0
    for i, a in enumerate(mv.V):
        for b in mv.V[i + 1:]:
            for s in sorted(set(by[a]) & set(by[b])):
                pa, pb = snd[a].get(s - 1), snd[b].get(s - 1)
                if not pa or not pb or min(s - pa.start, s - pb.start) >= held: continue
                q = voiceLeading.VoiceLeadingQuartet(note.Note(pa.pitch), note.Note(by[a][s].pitch), note.Note(pb.pitch), note.Note(by[b][s].pitch))
                c += bool(q.parallelFifth() or q.parallelOctave() or q.parallelUnison())
    return c
def notes(d, only=None): return Counter((t.name, n.start, n.dur, n.pitch) for t in d.tracks for n in t.notes if only in (None, t.name))
tot = {a: Counter() for a in "KP"}
print(f"{'':<5}{'before: par m21 offbeat':>24} | " + " | ".join(f"{a}: par m21 offbeat changed sop" for a in "KP"))
for p in sorted(glob.glob(f"{D}/orig/*.mx")):
    stem = os.path.basename(p)[:-3]; o = load(p); po, mo, (oo, _) = len(mv.parallels(o)), m21(o), mv.offbeat(o)
    row = f"{stem:<5}{po:>12}{mo:>4}{oo:>8} | "
    for a in "KP":
        d = load(f"{D}/{a}/{stem}/piece.mx")
        if d is None: row += f"{'unreadable or voices changed':<30} | "; tot[a]["failed"] += 1; continue
        if notes(d) == notes(o): row += f"{'not run yet (unchanged)':<30} | "; continue
        pn, mn, (on, _) = len(mv.parallels(d)), m21(d), mv.offbeat(d)
        ch = sum(((notes(o) - notes(d)) + (notes(d) - notes(o))).values()); sop = sum((notes(o, "soprano") - notes(d, "soprano")).values())
        row += f"{pn:>6}{mn:>4}{on:>8}{ch:>8}{sop:>4}  | "
        t = tot[a]; t["n"] += 1; t["before"] += po; t["left"] += pn; t["m21b"] += mo; t["m21"] += mn; t["ob"] += oo; t["oa"] += on; t["changed"] += ch; t["sop"] += sop
        t["lost"] += on < oo; t["gained"] += on > oo; t["clean"] += pn == 0
    print(row)
for a, name in (("K", "keep the motion"), ("P", "plain")):
    t = tot[a]
    if not t["n"]: print(f"{a} {name}: nothing scored"); continue
    print(f"{a} {name:<16} {t['n']} scored, {t['failed']} failed: parallels {t['before']} -> {t['left']} (music21 {t['m21b']} -> {t['m21']}), clean pieces {t['clean']}; "
          f"off-beat attacks {t['ob']} -> {t['oa']}, fell in {t['lost']} pieces, rose in {t['gained']}; note events changed {t['changed'] / t['n']:.1f} per piece; soprano notes changed {t['sop']}")
