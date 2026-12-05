"""Do pieces in different sets share a melody (or bass)? Compare interval sequences, transposition-invariant."""
from lib import *
from harm import *
import difflib
D = load()
def seq(p, v):
    ns = p.voices[v]
    return [(ns[i + 1][2] - ns[i][2]) for i in range(len(ns) - 1)]
def pcs(p, v):
    return [n[2] for n in p.voices[v]]
allp = [p for s in SETS for p in D[s]]
for v in ("soprano", "bass"):
    print("##", v, "best cross-piece match by interval-sequence ratio (difflib)")
    for p in allp:
        best = sorted(((difflib.SequenceMatcher(None, seq(p, v), seq(q, v), autojunk=False).ratio(), q) for q in allp if q is not p), key=lambda x: -x[0])[:3]
        print(f"{p.set}/{p.name}", " ".join(f"{q.set}/{q.name[:4]}:{r:.2f}{'=' if pcs(p,v)[:8]==pcs(q,v)[:8] else ''}" for r, q in best))
