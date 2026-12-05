import mido

TPQ = 480
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == 'b':
        acc, rest = -1, rest[1:]
    elif rest[0] == '#':
        acc, rest = 1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc


# durations in quarter notes, one list per bar
soprano = [
    [('G4', 1), ('Ab4', 1), ('Bb4', 1), ('Eb5', 1)],
    [('D5', 1), ('C5', 1), ('Bb4', 2)],
    [('Bb4', 1), ('Eb5', 1), ('C5', 1), ('D5', 1)],
    [('Eb5', 1), ('D5', 1), ('C5', 2)],
    [('Eb5', 1), ('F5', 1), ('Eb5', 1), ('Db5', 1)],
    [('C5', 1), ('Bb4', 1), ('Ab4', 2)],
    [('Bb4', 1), ('Eb5', 1), ('C5', 1), ('Ab4', 1)],
    [('G4', 1), ('F4', 1), ('Eb4', 2)],
]
alto = [
    [('Eb4', 1), ('D4', 1), ('Eb4', 1), ('Ab4', 1)],
    [('F4', .5), ('G4', .5), ('F4', 1), ('F4', 2)],
    [('G4', 1), ('G4', 1), ('Ab4', 1), ('G4', 1)],
    [('G4', 1), ('Ab4', .5), ('G4', .5), ('Eb4', 2)],
    [('Ab4', 1), ('Ab4', 1), ('Bb4', 2)],
    [('Ab4', 1.5), ('G4', .5), ('Eb4', 2)],
    [('F4', 1), ('Eb4', 1), ('Eb4', 2)],
    [('Eb4', 1.5), ('D4', .5), ('Bb3', 2)],
]
tenor = [
    [('Bb3', 2), ('Bb3', 1), ('C4', 1)],
    [('Bb3', 1), ('Eb4', 1.5), ('D4', 1.5)],
    [('Eb4', .5), ('D4', .5), ('C4', 1), ('C4', 1), ('B3', 1)],
    [('C4', 1), ('D4', .5), ('B3', .5), ('C4', 1), ('Bb3', 1)],
    [('C4', 1), ('C4', 1), ('Eb4', 2)],
    [('Eb4', 1), ('Db4', 1), ('C4', 1), ('C4', .5), ('Bb3', .5)],
    [('Ab3', 1), ('G3', .5), ('Bb3', .5), ('C4', 1), ('C4', 1)],
    [('Bb3', 1), ('Ab3', 1.5), ('G3', 1.5)],
]
bass = [
    [('Eb3', 1), ('F3', 1), ('G3', 1), ('Ab3', 1)],
    [('Bb3', 1), ('A3', 1), ('Bb3', 1), ('Ab3', 1)],
    [('G3', 1), ('C3', .5), ('Eb3', .5), ('F3', 2)],
    [('Eb3', 1), ('F3', .5), ('G3', .5), ('C3', 2)],
    [('Ab2', .5), ('C3', .5), ('F3', 1), ('G3', 1.5), ('Eb3', .5)],
    [('Ab3', 1), ('Eb3', 1), ('Ab2', 1), ('C3', 1)],
    [('D3', 1), ('Eb3', 1), ('Ab3', .5), ('G3', .5), ('F3', 1)],
    [('Bb3', 1), ('Bb2', 1), ('Eb3', 2)],
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 70),
          ('tenor', tenor, 72), ('bass', bass, 78)]

for ch, (name, bars, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Eb', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for i, bar in enumerate(bars):
        assert abs(sum(d for _, d in bar) - 4) < 1e-9
        for j, (nm, d) in enumerate(bar):
            delta = 0
            if ch == 0 and i == 7 and j == 0:
                # broaden the final cadence
                tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(56), time=0))
            tr.append(mido.Message('note_on', channel=ch, note=p(nm), velocity=vel, time=delta))
            tr.append(mido.Message('note_off', channel=ch, note=p(nm), velocity=0, time=int(d * TPQ)))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e11.mid')
