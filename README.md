# mx: music as text

`mx.py` turns a MIDI file into a plain-text grid and back. One file, Python 3.9+.

```
python3 mx.py import piece.mid -o piece.mx --grid 16     # MIDI to text (16 cells per 4/4 bar; use 12 for 3/4)
python3 mx.py roll piece.mx                              # a text piano roll with bar and beat rulers
python3 mx.py check piece.mx                             # format errors
python3 mx.py render piece.mx -o piece.mid               # text back to MIDI
```

In a bar row a note is `C5`, `-` holds the note before it, `.` is a rest. Every bar has exactly
`grid` cells. `import mx` also works from Python: `mx.read_midi(bytes)` gives the raw notes, and
`mx.parse(text, name)` gives tracks with `.notes` (each with `.start`, `.dur` in cells, `.pitch`).
