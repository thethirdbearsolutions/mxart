import mido

TPQ = 480
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == '#':
        acc, rest = 1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc

# (pitch, length in quarter notes); one line per bar
soprano = [
    ('G4', 1), ('A4', 1), ('B4', 1),
    ('D5', 2), ('B4', 1),
    ('E5', 1), ('D5', 1), ('B4', 1),
    ('A4', 3),
    ('D5', 1), ('B4', 1), ('G4', 1),
    ('A4', 1), ('B4', 1), ('C#5', 1),
    ('D5', 1), ('E5', 2),
    ('D5', 3),
    ('D5', 1), ('C5', 1), ('B4', 1),
    ('E5', 1), ('D5', 1), ('C5', 1),
    ('B4', 1), ('A4', 2),
    ('G4', 3),
]
alto = [
    ('D4', 1), ('D4', .5), ('E4', .5), ('D4', 1),
    ('F#4', 1), ('A4', .5), ('F#4', .5), ('G4', 1),
    ('G4', 1), ('G4', .5), ('F#4', .5), ('G4', 1),
    ('G4', 1), ('F#4', 2),
    ('G4', 1), ('G4', .5), ('F#4', .5), ('E4', 1),
    ('F#4', 1), ('G4', 1), ('E4', .5), ('G4', .5),
    ('F#4', 1), ('G4', 3),            # held over the barline: 4-3 suspension
    ('F#4', 2),
    ('G4', 2), ('F#4', 1),
    ('G4', 1), ('G4', .5), ('F#4', .5), ('E4', 1),
    ('G4', 1), ('F#4', 1), ('F#4', .5), ('E4', .5),
    ('D4', 3),
]
tenor = [
    ('B3', 1), ('A3', 1), ('G3', .5), ('B3', .5),
    ('D4', 1), ('C4', 1), ('B3', 1),
    ('C4', 1), ('D4', .5), ('C4', .5), ('B3', 1),
    ('E4', 1), ('D4', 2),
    ('D4', 1), ('B3', 2),
    ('A3', .5), ('B3', .5), ('D4', 1), ('A3', 1),
    ('D4', 2.5), ('C#4', .5),
    ('D4', 2), ('C4', 1),
    ('B3', 1), ('C4', 1), ('A3', 1),
    ('G3', .5), ('B3', .5), ('D4', 1), ('A3', 1),
    ('D4', 2), ('C4', 2),             # held over the barline: 4-3 suspension
    ('B3', 2),
]
bass = [
    ('G3', 1), ('F#3', 1), ('G3', .5), ('E3', .5),
    ('D3', 2), ('E3', 1),
    ('C3', 1), ('B2', 1), ('E3', .5), ('D3', .5),
    ('C#3', 1), ('D3', 1), ('C3', 1),
    ('B2', 1), ('E3', .5), ('F#3', .5), ('G3', 1),
    ('D3', 1), ('G3', 1), ('A3', 1),
    ('B3', .5), ('A3', .5), ('G3', 1), ('A3', 1),
    ('D3', 3),
    ('G3', .5), ('F#3', .5), ('E3', 1), ('D#3', 1),
    ('E3', 1), ('B2', 1), ('C3', 1),
    ('D3', 1), ('D3', 2),
    ('G2', 3),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 68), ('tenor', tenor, 70), ('bass', bass, 76)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='G', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(84), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for name_, ql in notes:
        t = int(round(ql * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=p(name_), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(name_), velocity=0, time=t))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e03.mid')
