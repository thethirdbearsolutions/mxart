import mido

TPQ = 480
E = TPQ // 2  # eighth note
OUT = "/home/user/mxbench/model/chorale_both/f07.mid"

NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pitch(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NOTE[letter] + acc


# Each voice: bars separated by '|', notes as "Pitch:length-in-eighths"
voices = {
    'soprano': "A4:2 A4:2 Bb4:2 C5:2 | D5:2 C5:1 Bb4:1 A4:4 | C5:2 D5:2 C5:2 Bb4:2 | A4:2 B4:2 C5:4 |"
               "C5:2 Bb4:2 A4:2 G4:2 | F4:2 E4:2 D4:4 | F4:2 G4:2 A4:2 Bb4:2 | A4:2 G4:2 F4:4",
    'alto':    "F4:2 F4:2 G4:2 F4:2 | F4:2 F4:1 E4:1 F4:4 | F4:2 F4:1 E4:1 F4:2 G4:2 | F4:2 G4:1 F4:1 E4:4 |"
               "F4:2 E4:2 F4:2 E4:2 | D4:3 C#4:1 A3:4 | D4:2 D4:1 E4:1 F4:2 G4:2 | F4:3 E4:1 C4:4",
    'tenor':   "C4:2 D4:2 D4:2 C4:2 | Bb3:2 A3:1 G3:1 F3:4 | A3:2 A3:2 C4:2 D4:2 | D4:1 C4:1 D4:2 C4:4 |"
               "C4:1 D4:1 C4:2 C4:2 A3:2 | A3:2 A3:1 G3:1 F3:4 | Bb3:2 Bb3:2 A3:2 D4:2 | C4:2 Bb3:2 A3:4",
    'bass':    "F3:1 E3:1 D3:1 C3:1 Bb2:2 A2:2 | Bb2:2 C3:2 F2:4 | F3:1 E3:1 D3:2 A3:2 G3:2 | D3:2 G3:2 C3:4 |"
               "A3:2 G3:2 F3:1 D3:1 C#3:2 | D3:2 A2:2 D3:4 | Bb2:1 A2:1 G2:2 D3:1 C3:1 Bb2:2 | C3:2 C3:2 F2:4",
}

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, text) in enumerate(voices.items()):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='F', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    vel = 80 if ch == 0 else 70
    for tok in text.replace('|', ' ').split():
        p, n = tok.split(':')
        tr.append(mido.Message('note_on', channel=ch, note=pitch(p), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=pitch(p), velocity=0, time=int(n) * E))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save(OUT)
