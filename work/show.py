"""Print a piece as a grid: one column per eighth (or 16th if needed), one row per voice."""
from lib import *
import sys
def show(p):
    unit = F(1, 4) if any((n[0] * 2).denominator > 1 or ((n[1]-n[0]) * 2).denominator > 1 for v in p.voices.values() for n in v) else F(1, 2)
    print(f"## {p.set}/{p.name} {p.num}/{p.den} unit={unit}")
    nb = int(-(-p.end // p.bar))
    per = int(p.bar / unit)
    for b0 in range(0, nb, 4):
        for v in VOICES:
            row = []
            for b in range(b0, min(nb, b0 + 4)):
                cells = []
                for k in range(per):
                    t = b * p.bar + k * unit
                    x = "."
                    for s, e, pi, _ in p.voices[v]:
                        if s == t: x = nn(pi)
                        elif s < t < e: x = "-"
                    cells.append(x.ljust(4))
                row.append("".join(cells))
            print(f"{v[0].upper()} {b0+1:2d}| " + "| ".join(row))
        print()
if __name__ == "__main__":
    D = load()
    for a in sys.argv[1:]:
        s, n = a.split("/")
        for p in D[s]:
            if n == "*" or p.name.startswith(n): show(p)
