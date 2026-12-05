import mido

TPQ = 480
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pitch(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NAMES[letter] + acc


def voice(text):
    out = []
    for tok in text.split():
        if tok == '|':
            continue
        n, _, d = tok.partition(':')
        out.append((pitch(n), float(d) if d else 1.0))
    return out


soprano = voice("""
A4 C5 B4 A4 | D5 C5 B4:2 |
B4 C5 D5 E5 | F5 D5 C5:2 |
E5 F5 G5 F5 | E5 E5 D5:2 |
F5 E5 D5 C5 | B4 D5 E5:2 |
C5 B4 A4 D5 | C5 B4 A4:2
""")

alto = voice("""
E4 F4:2 E4 | D4 E4 E4:2 |
E4 E4 G4:2.5 F4:1.5 E4:2 |
A4 A4:.5 F4:.5 A4:.5 G4:.5 A4 | Bb4 A4:.5 G4:.5 F4:2 |
F4:.5 A4:.5 G4 G4 G4:.5 E4:.5 | F4 A4:2 G#4 |
A4 G#4 A4 F4 | F#4 E4:.5 D4:1.5 C#4
""")

tenor = voice("""
C4:.5 B3:.5 A3 A3 A3:.5 C4:.5 | A3 A3:2 G#3 |
G3:.5 B3:.5 A3:.5 C4:.5 B3 C4 | A3 B3 C4:2 |
E4 D4 C#4 D4:2.5 C#4:.5 D4:2 |
C4:2 B3 C4 | D4:.5 E4:.5 D4 B3:2 |
E4 E4:.5 D4:.5 C4 A3 | A3 G#3 A3:2
""")

bass = voice("""
A3:.5 G3:.5 F3:.5 E3:.5 D3 C3:.5 E3:.5 | F3 E3 E2:2 |
E3 A2 G2 C3 | F3 G3:.5 G2:.5 C3:2 |
C#3 D3 E3 F3 | G3 A3:.5 A2:.5 D3:2 |
A3 G3 F3 E3 | D3 F3 E3:2 |
A3 E3 F3:.5 E3:.5 D3 | D#3 E3:.5 E2:.5 A2:2
""")

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes) in enumerate(
        [('soprano', soprano), ('alto', alto), ('tenor', tenor), ('bass', bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Am', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    vel = 78 if ch == 0 else 68 if ch < 3 else 74
    for p, d in notes:
        t = int(round(d * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=p, velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p, velocity=0, time=t))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e02.mid')
