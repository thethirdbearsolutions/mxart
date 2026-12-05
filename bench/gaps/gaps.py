"""Two gaps the blind reader pointed out in the parallel check, measured on Bach and on the model sets.

shipped : both voices sounding in adjacent cells, same interval class (5th or 8ve), same direction.
rest    : the same, but from each voice's previous note to its next when a rest of up to one beat
          sits between them in either voice (the shipped check sees nothing there).
beat    : the notes sounding on consecutive beats form the parallel, with something moving in between
          (so the adjacent-cell check does not see it).
Rates are per 1,000 beat-to-beat moves in which both voices change, so the three columns share a base.
"""
import sys, glob, os
from itertools import combinations
sys.path.insert(0, "/home/user/mxart-repo")
import mxart
ROOT = "/home/user/mxart-repo/bench/model"; BACH = "/home/user/mxbench/human/chorale"
SETS = [("Bach", BACH), ("model, no sentence", f"{ROOT}/chorale"), ("fifths sentence", f"{ROOT}/chorale_hint"),
        ("motion sentence", f"{ROOT}/chorale_motion"), ("both sentences", f"{ROOT}/chorale_both")]

def load(path):
    data = open(path, "rb").read(); ts = mxart.read_midi(data)["timesigs"]; grid = ts[0][1] * 16 // ts[0][2]
    text, _ = mxart.from_midi(data, grid)
    return mxart.parse(text, path)

def count(d):
    vs = [t for t in d.tracks if t.notes][:4]; c = d.grid // d.num; total = d.nbars * d.grid
    snd = []
    for t in vs:
        m = {}
        for n in t.notes:
            for k in range(n.dur): m[n.start + k] = n
        snd.append(m)
    par = lambda p0, q0, p1, q1: p0 != p1 and q0 != q1 and (p0 - q0) % 12 == (p1 - q1) % 12 and (p0 - q0) % 12 in (0, 7) and (p1 - p0) * (q1 - q0) > 0
    ship = rest = beat = base = 0
    for a, b in combinations(range(len(vs)), 2):
        A, B = snd[a], snd[b]
        for cell in range(1, total):
            x0, y0, x1, y1 = A.get(cell - 1), B.get(cell - 1), A.get(cell), B.get(cell)
            if x0 and y0 and x1 and y1 and par(x0.pitch, y0.pitch, x1.pitch, y1.pitch): ship += 1
            # across a short rest: at this cell both sound and at least one has just come out of a rest
            if x1 and y1 and (x1.start == cell or y1.start == cell) and not (x0 and y0):
                px = next((A[k] for k in range(cell - 1, max(-1, cell - 1 - c), -1) if A.get(k)), None)
                py = next((B[k] for k in range(cell - 1, max(-1, cell - 1 - c), -1) if B.get(k)), None)
                if px and py and par(px.pitch, py.pitch, x1.pitch, y1.pitch): rest += 1
        for bt in range(c, total, c):
            x0, y0, x1, y1 = A.get(bt - c), B.get(bt - c), A.get(bt), B.get(bt)
            if not (x0 and y0 and x1 and y1) or x0.pitch == x1.pitch or y0.pitch == y1.pitch: continue
            base += 1
            if par(x0.pitch, y0.pitch, x1.pitch, y1.pitch):
                xa, ya = A.get(bt - 1), B.get(bt - 1)
                if not (xa is x0 and ya is y0): beat += 1      # something moved or rested in between
    return ship, rest, beat, base

if __name__ == "__main__":
    print(f"{'set':22s} pieces  shipped  across-rest  beat-to-beat   per 1,000 beat moves (pieces affected)")
    for name, path in SETS:
        tot = [0, 0, 0, 0]; aff = [0, 0, 0]; files = sorted(glob.glob(path + "/*.mid"))
        for f in files:
            r = count(load(f)); tot = [x + y for x, y in zip(tot, r)]; aff = [x + (y > 0) for x, y in zip(aff, r)]
        k = 1000 / tot[3]
        print(f"{name:22s} {len(files):4d}   {tot[0]:4d} {tot[0]*k:5.1f} ({aff[0]:2d})  {tot[1]:4d} {tot[1]*k:5.1f} ({aff[1]:2d})  {tot[2]:4d} {tot[2]*k:5.1f} ({aff[2]:2d})")
