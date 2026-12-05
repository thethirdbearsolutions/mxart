"""Set up the repair-with-motion test. Run from the repo root: python3 bench/repair-keep-motion/prep.py OUTDIR"""
import glob, os, shutil, sys
sys.path.insert(0, "."); sys.path.insert(0, "listening/round2"); sys.path.insert(0, "bench/sentence-motion")
import mxart, make_versions as mv, score
OUT = sys.argv[1]; rows = []
for p in sorted(glob.glob("bench/model/chorale_motion/e*.mid")):
    stem = os.path.basename(p)[:-4]; d = mv.load(p, score.KEYS[stem]); par = mv.parallels(d)
    if not par: continue
    rows.append((stem, len(par), mv.offbeat(d)))
    for arm in "KP":
        dd = f"{OUT}/{arm}/{stem}"; os.makedirs(dd, exist_ok=True)
        open(f"{dd}/piece.mx", "w").write(mv.text_of(d)); shutil.copy("mxart.py", f"{dd}/mxart.py"); shutil.copy("README.md", f"{dd}/README.md")
    os.makedirs(f"{OUT}/orig", exist_ok=True); open(f"{OUT}/orig/{stem}.mx", "w").write(mv.text_of(d))
print(len(rows), "chorales with a mid-phrase parallel:", rows, "total parallels", sum(r[1] for r in rows))
