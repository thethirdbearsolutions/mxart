"""Shared loader for the blind read. Times are in quarter notes (Fractions)."""
import sys, os, glob
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import mx

ROOT = os.path.join(os.path.dirname(__file__), "..", "sets")
SETS = "WXYZ"
VOICES = ["soprano", "alto", "tenor", "bass"]
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]

def nn(p):
    return f"{NAMES[p % 12]}{p // 12 - 1}"

class Piece:
    def __init__(self, path):
        self.path = path
        self.set = os.path.basename(os.path.dirname(path))
        self.name = os.path.basename(path)[:-4]
        m = mx.read_midi(open(path, "rb").read())
        self.raw = m
        div = m["div"]
        self.num, self.den = m["timesigs"][0][1:] if m["timesigs"] else (4, 4)
        self.ntimesig = len(m["timesigs"]); self.tempos = m["tempos"]
        self.bar = F(4 * self.num, self.den)        # quarters per bar
        self.voices = {}
        self.extra = []
        for tr in m["tracks"]:
            nm = (tr["name"] or "").lower()
            notes = sorted((F(s, div), F(e, div), p, v) for s, e, p, v, c in tr["notes"])
            if nm in VOICES:
                self.voices[nm] = notes
            elif notes:
                self.extra.append((nm, notes))
        self.end = max((n[1] for v in self.voices.values() for n in v), default=F(0))
        self.start = min((n[0] for v in self.voices.values() for n in v), default=F(0))

    def pitch_at(self, voice, t):
        for s, e, p, _ in self.voices.get(voice, []):
            if s <= t < e:
                return p
        return None

    def onsets(self):
        return sorted({n[0] for v in self.voices.values() for n in v})

    def slices(self):
        """[(t, (S,A,T,B pitches or None), set of voices attacking)] at every onset in any voice."""
        out = []
        for t in self.onsets():
            ps = tuple(self.pitch_at(v, t) for v in VOICES)
            att = tuple(any(n[0] == t for n in self.voices.get(v, [])) for v in VOICES)
            out.append((t, ps, att))
        return out

    def loc(self, t):
        b = int(t // self.bar)
        return f"bar {b + 1} beat {float((t - b * self.bar) * self.den / 4) + 1:g}"

def load():
    return {s: [Piece(p) for p in sorted(glob.glob(os.path.join(ROOT, s, "*.mid")))] for s in SETS}
