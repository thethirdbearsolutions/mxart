"""Score the motion-sentence chorales against the two earlier batches and Bach. Run from the repo root."""
import glob, json, os, statistics as st, sys
sys.path.insert(0, "."); sys.path.insert(0, "listening/round2")
import mxart, make_versions as mv
from collections import Counter
BACH = os.environ.get("BACH_DIR", "/home/user/mxbench/human")
KEYS = dict(mv.KEYS); KEYS.update({f"{x}{i:02d}": KEYS[f"c{i:02d}"] for i in range(1, 17) for x in "efg"})
def moves(d):
    snd = [{n.start + k: n.pitch for n in mv.track(d, v).notes for k in range(n.dur)} for v in mv.V]; n = 0
    for a in range(4):
        for b in range(a + 1, 4):
            for c in range(1, d.nbars * d.grid):
                p = (snd[a].get(c - 1), snd[b].get(c - 1), snd[a].get(c), snd[b].get(c))
                n += None not in p and p[0] != p[2] and p[1] != p[3]
    return n
def batch(label, docs):
    share, par5, par8, mv_, mono, newr, bad = [], 0, 0, 0, 0, [], 0
    for d in docs:
        if sorted(t.name for t in d.tracks) != sorted(mv.V): bad += 1; continue
        o, a = mv.offbeat(d); share.append(100 * o / a)
        pw = [w for w in mxart.part_writing(d, mv.V) if "held" not in w]
        par5 += sum(w.startswith("W_PARALLEL_5TH") for w in pw); par8 += sum(w.startswith("W_PARALLEL_8VE") for w in pw); mv_ += moves(d)
        mono += sum(w.startswith("W_MONOTONE") for w in mxart.lint(d, None)[1])
        m = mxart.measures(d); newr.append(m["newrhythm"])
    if not share: print(f"{label:<34}  0 pieces"); return []
    v = sorted(share)
    print(f"{label:<34}{len(share):>3} pieces   off-beat share of lower-voice attacks: median {st.median(v):5.1f}%  (range {v[0]:.0f} to {v[-1]:.0f})   "
          f"parallel 5ths {1000 * par5 / mv_:5.1f}, 8ves {1000 * par8 / mv_:4.1f} per 1000 moves   monotone voices {mono}   new-rhythm bars {st.median(newr):.0f}%"
          + (f"   ({bad} skipped: voices not as asked)" if bad else ""))
    return v
if __name__ == "__main__":
    def model(pattern):
        out = []
        for p in sorted(glob.glob(pattern)):
            stem = os.path.basename(p)[:-4]
            if stem == "c13": continue
            try: out.append(mv.load(p, KEYS[stem]))
            except Exception as e: print("unreadable", p, type(e).__name__)
        return out
    batch("no sentence (c01-c16, less c13)", model("bench/model/chorale/c*.mid"))
    batch("parallel-fifths sentence (d)", model("bench/model/chorale_hint/d*.mid"))
    e = batch("motion sentence (e)", model("bench/model/chorale_motion/e*.mid"))
    batch("both sentences (f)", model("bench/model/chorale_both/f*.mid"))
    if os.path.exists(f"{BACH}/meta.json"):
        meta = json.load(open(f"{BACH}/meta.json")); docs = []
        for k in sorted(meta):
            if k.startswith("chorale/"): docs.append(mv.load(f"{BACH}/{k}", f"{meta[k]['key']} {meta[k]['mode']}"))
        batch("Bach chorales, whole", docs)
