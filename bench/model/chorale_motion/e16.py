import mido

TPQ = 480
E = TPQ // 2  # eighth
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def pitch(n):
    octv = int(n[-1]); name = n[:-1]
    p = NAMES[name[0]] + (-1 if name[1:] == 'b' else 1 if name[1:] == '#' else 0)
    return p + 12 * (octv + 1)

# each voice: "note:length-in-eighths", bars separated by |
soprano = """C5:2 C5:2 Db5:2 C5:2 | Bb4:2 Ab4:2 G4:4 |
C5:2 Eb5:2 Db5:2 C5:2 | Bb4:2 Bb4:2 Ab4:4 |
C5:2 Db5:2 Eb5:2 F5:2 | Eb5:2 Db5:2 C5:4 |
Ab4:2 Bb4:2 C5:2 Db5:2 | C5:3 Bb4:1 Ab4:2 G4:2 |
F4:2 G4:2 Ab4:2 G4:2 | F4:8"""
alto = """Ab4:2 G4:2 F4:4 | F4:2 F4:4 E4:2 |
Ab4:4 G4:2 Ab4:2 | F4:2 G4:2 Eb4:4 |
F4:4 Ab4:3 Bb4:1 | Ab4:2 F4:3 E4:3 |
F4:2 E4:2 F4:4 | G4:2 F4:4 E4:2 |
F4:4 F4:3 E4:1 | C4:8"""
tenor = """C4:2 C4:1 Bb3:1 Ab3:1 Bb3:1 C4:2 | Db4:2 Ab3:2 C4:4 |
Eb4:2 Eb4:1 F4:1 Eb4:2 Eb4:2 | Db4:5 C4:3 |
Eb4:2 Db4:2 C4:2 Db4:2 | C4:2 Bb3:1 Ab3:1 G3:4 |
C4:2 Db4:2 C4:2 Ab3:2 | Bb3:2 Ab3:1 Bb3:1 C4:2 C4:1 Bb3:1 |
Ab3:2 Db4:2 C4:2 C4:1 Bb3:1 | Bb3:2 A3:6"""
bass = """F3:2 E3:2 F3:1 G3:1 Ab3:2 | Db3:2 C3:2 C3:4 |
Ab3:1 Bb3:1 C4:2 Bb3:2 Ab3:2 | Db3:2 Eb3:2 Ab2:4 |
A3:2 Bb3:2 Ab3:2 Db3:1 Eb3:1 | F3:2 Bb2:2 C3:4 |
F3:2 G3:2 Ab3:1 G3:1 F3:2 | E3:2 F3:1 G3:1 Ab3:2 C3:2 |
Db3:1 C3:1 Bb2:2 C3:4 | F2:8"""

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, data, vel) in enumerate([('soprano', soprano, 84), ('alto', alto, 68),
                                        ('tenor', tenor, 68), ('bass', bass, 74)]):
    tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Fm', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(63), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for tok in data.replace('|', ' ').split():
        n, d = tok.split(':')
        tr.append(mido.Message('note_on', channel=ch, note=pitch(n), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=pitch(n), velocity=0, time=int(d) * E))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e16.mid')
