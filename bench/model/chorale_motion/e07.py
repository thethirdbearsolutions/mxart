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


# (note, length in quarter notes); one line per bar (ties run across lines)
soprano = [
    ('A4', 1), ('Bb4', 1), ('C5', 1), ('A4', 1),
    ('C5', 1), ('Bb4', 1), ('A4', 2),
    ('A4', 1), ('A4', 1), ('B4', 1), ('C5', 1),
    ('D5', 1), ('B4', 1), ('C5', 2),
    ('C5', 1), ('A4', 1), ('D5', 1), ('E5', 1),
    ('F5', 1), ('E5', 1), ('D5', 2),
    ('Bb4', 1), ('C5', 1), ('D5', 1), ('Eb5', 1),
    ('C5', 1), ('A4', 1), ('Bb4', 2),
    ('C5', 1), ('A4', 1), ('D5', 1), ('C5', 1),
    ('Bb4', 1), ('G4', 1), ('A4', 1), ('G4', 1),
    ('F4', 4),
]
alto = [
    ('F4', 1), ('E4', 1), ('F4', .5), ('G4', .5), ('F4', 1),
    ('F4', 1), ('E4', 1), ('F4', 2),
    ('F4', 1), ('F4', 1), ('G4', .5), ('F4', .5), ('E4', 1),
    ('F4', 1), ('F4', 1), ('E4', 2),
    ('F4', 1), ('G4', 1), ('F4', 1), ('G4', 1),
    ('F4', 1), ('G4', 1), ('F4', 2),
    ('F4', 1), ('F4', .5), ('Eb4', .5), ('D4', .5), ('F4', .5), ('Eb4', 1),
    ('F4', 1), ('Eb4', 1), ('D4', 2),
    ('E4', 1), ('F4', 1), ('F4', .5), ('E4', .5), ('F4', 1),
    ('G4', 1), ('F4', 1), ('F4', 1), ('E4', .5), ('D4', .5),
    ('C4', 4),
]
tenor = [
    ('C4', 2), ('C4', 1), ('D4', .5), ('C4', .5),
    ('A3', 1), ('G3', 1.5), ('F3', 1.5),
    ('C4', 1), ('D4', 1), ('D4', 1), ('C4', .5), ('B3', .5),
    ('A3', 1), ('D4', 1.5), ('C4', 1.5),
    ('A3', 2), ('A3', 1), ('Bb3', .5), ('C4', .5),
    ('D4', 1.5), ('C#4', .5), ('D4', 2),
    ('D4', 1), ('C4', 1), ('Bb3', 1), ('Bb3', 1.5),
    ('A3', .5), ('C4', 1), ('Bb3', 1.5), ('A3', .5),
    ('G3', 1), ('C4', 1), ('A3', 1), ('A3', .5), ('C4', .5),
    ('D4', 1), ('D4', 1), ('C4', 1), ('Bb3', 2),
    ('A3', 3),
]
bass = [
    ('F3', 1), ('G3', 1), ('A3', 1), ('D3', 1),
    ('C3', 1), ('C3', 1), ('F2', 2),
    ('F3', .5), ('E3', .5), ('D3', 1), ('G3', 1), ('A3', .5), ('G3', .5),
    ('F3', 1), ('G3', .5), ('G2', .5), ('C3', 2),
    ('F3', .5), ('D3', .5), ('C#3', 1), ('D3', 1), ('G3', 1),
    ('A3', 1), ('A2', 1), ('D3', 1.5), ('C3', .5),
    ('Bb2', 1), ('A2', 1), ('Bb2', .5), ('A2', .5), ('G2', 1),
    ('F2', 1), ('F3', 1), ('Bb2', 2),
    ('Bb2', 1), ('A2', .5), ('C3', .5), ('D3', 1), ('F3', 1),
    ('Bb2', 1), ('B2', 1), ('C3', 2),
    ('F2', 4),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 70),
          ('tenor', tenor, 72), ('bass', bass, 76)]

for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4,
                                   denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='F', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66),
                                   time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for note, length in notes:
        ticks = int(round(length * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=p(note),
                               velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(note),
                               velocity=0, time=ticks))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e07.mid')
