import mido

TPQ = 480
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc

def v(s):
    out = []
    for tok in s.replace('|', ' ').split():
        n, d = tok.split(':')
        out.append((p(n), float(d)))
    return out

soprano = v("""A4:1 A4:1 D5:1 | C#5:1 D5:1 E5:1 | F5:1 E5:1 D5:1 | E5:3 |
               A4:1 Bb4:1 C5:1 | D5:1 E5:1 F5:1 | G5:1 F5:1 E5:1 | F5:3 |
               A4:1 D5:1 C5:1 | Bb4:1 A4:1 G4:1 | F4:1 G4:1 E4:1 | D4:3""")
alto = v("""F4:1 F4:1 D4:1 | E4:1 F4:1 A4:1 | A4:2 A4:1 | Bb4:1 A4:2 |
            D4:1 D4:0.5 E4:0.5 F4:1 | F4:1 G4:1 F4:1 | Bb4:1.5 A4:0.5 G4:2 | F4:2 |
            F4:0.5 G4:0.5 A4:1 A4:1 | G4:1 F4:1 E4:1 | D4:1 D4:1.5 C#4:0.5 | A3:3""")
tenor = v("""A3:1 A3:1 G3:1 | E3:1 A3:1 A3:1 | A3:0.5 B3:0.5 C#4:1 D4:1 | D4:2 C#4:1 |
             A3:1 G3:1 C4:1 | Bb3:1 C4:1 C4:1 | D4:1 C4:1 Bb3:2 | A3:2 |
             D4:2 D4:1 | D4:1 D4:1 C#4:1 | D4:0.5 A3:0.5 G3:1 G3:2 | F#3:2""")
bass = v("""D3:1 D3:0.5 C3:0.5 Bb2:1 | A2:1 F3:0.5 D3:0.5 C#3:1 | D3:1 E3:1 F3:1 | G3:1 A3:1 A2:1 |
            D3:1 Bb2:1 A2:1 | Bb2:2 A2:0.5 C3:0.5 | Bb2:1 C3:2 | F2:3 |
            D3:0.5 E3:0.5 F3:1 F#3:1 | G3:0.5 E3:0.5 D3:1 E3:1 | F3:1 Bb2:1 A2:1 | D2:3""")

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes, vel) in enumerate([('soprano', soprano, 84), ('alto', alto, 70),
                                         ('tenor', tenor, 70), ('bass', bass, 78)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Dm', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(80), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for pitch, dur in notes:
        t = int(round(dur * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=pitch, velocity=0, time=t))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e08.mid')
