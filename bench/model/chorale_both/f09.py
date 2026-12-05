import mido

TPQ = 480
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NOTE[letter] + acc

# (pitch, length in quarter notes); one list per bar
soprano = [
    [('Bb4', 1), ('C5', 1), ('D5', 1), ('Bb4', 1)],
    [('Eb5', 1), ('D5', 1), ('C5', 2)],
    [('D5', 1), ('C5', 1), ('Bb4', 1), ('C5', 1)],
    [('A4', 1), ('G4', 1), ('F4', 2)],
    [('Bb4', 1), ('C5', 1), ('D5', 1), ('Eb5', 1)],
    [('D5', 1), ('C5', 1), ('Bb4', 2)],
    [('D5', 1), ('F5', 1), ('Eb5', 1), ('D5', 1)],
    [('Eb5', 1), ('D5', .5), ('C5', .5), ('Bb4', 2)],
]
alto = [
    [('F4', 1), ('F4', 1), ('F4', 1), ('D4', 1)],
    [('G4', 1), ('F4', 1), ('F4', 2)],
    [('F4', 1), ('F4', .5), ('E4', .5), ('D4', 1), ('G4', 1)],
    [('F4', 1), ('F4', .5), ('E4', .5), ('C4', 2)],
    [('F4', 1), ('Eb4', 1), ('D4', 1), ('C4', 1)],
    [('Bb3', 1), ('A3', 1), ('Bb3', 1), ('D4', 1)],
    [('D4', 1), ('C4', .5), ('Bb3', .5), ('A3', 1), ('Bb3', 1)],
    [('C4', 1), ('F4', .5), ('Eb4', .5), ('D4', 2)],
]
tenor = [
    [('D4', 1), ('C4', 1), ('Bb3', 1), ('Bb3', 1)],
    [('Bb3', 2), ('Bb3', 1), ('A3', 1)],
    [('Bb3', 1), ('A3', 1), ('Bb3', 1), ('Bb3', 1)],
    [('A3', 1), ('C4', .5), ('Bb3', .5), ('A3', 2)],
    [('Bb3', 1), ('A3', 1), ('Bb3', .5), ('A3', .5), ('G3', 1)],
    [('G3', 1), ('F#3', 1), ('G3', 2)],
    [('F3', 1), ('F3', .5), ('G3', .5), ('F3', 1), ('F3', 1)],
    [('G3', 1), ('Bb3', .5), ('A3', .5), ('Bb3', 2)],
]
bass = [
    [('Bb3', 1), ('A3', 1), ('Bb3', .5), ('A3', .5), ('G3', 1)],
    [('Eb3', 1), ('F3', 1), ('F2', 2)],
    [('D3', 1), ('F3', 1), ('G3', 1), ('E3', 1)],
    [('F3', 1), ('C3', 1), ('F3', 1), ('Eb3', 1)],
    [('D3', 1), ('C3', 1), ('Bb2', 1), ('C3', 1)],
    [('D3', 1), ('D3', 1), ('G2', 2)],
    [('Bb2', 1), ('A2', 1), ('C3', 1), ('Bb2', 1)],
    [('Eb3', 1), ('F3', 1), ('Bb2', 2)],
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, bars) in enumerate([('soprano', soprano), ('alto', alto),
                                   ('tenor', tenor), ('bass', bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Bb', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(72), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for bar in bars:
        for name_, q in bar:
            n = p(name_)
            tr.append(mido.Message('note_on', channel=ch, note=n, velocity=78, time=0))
            tr.append(mido.Message('note_off', channel=ch, note=n, velocity=0, time=int(q * TPQ)))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f09.mid')
