import mido

TPQ = 480
Q, E, H, DH = 480, 240, 960, 1440
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NAMES[letter] + acc


soprano = [
    ('A4', Q), ('D5', Q), ('E5', Q),
    ('F5', H), ('E5', Q),
    ('D5', Q), ('C#5', Q), ('D5', Q),
    ('E5', DH),
    ('F5', Q), ('E5', Q), ('D5', Q),
    ('C5', Q), ('D5', Q), ('Bb4', Q),
    ('A4', Q), ('G4', H),
    ('F4', DH),
    ('C5', Q), ('Bb4', Q), ('A4', Q),
    ('D5', Q), ('E5', Q), ('F5', Q),
    ('G5', Q), ('F5', Q), ('E5', Q),
    ('D5', DH),
]
alto = [
    ('F4', E), ('G4', E), ('A4', Q), ('G4', Q),
    ('F4', H), ('G4', Q),
    ('F4', Q), ('E4', Q), ('D4', Q),
    ('D4', Q), ('C#4', H),
    ('D4', Q), ('G4', Q), ('G4', Q),
    ('E4', Q), ('F4', Q), ('G4', Q),
    ('F4', H), ('E4', Q),
    ('C4', DH),
    ('C4', Q), ('F4', Q), ('E4', Q),
    ('A4', Q), ('G4', Q), ('F4', E), ('A4', E),
    ('Bb4', Q), ('A4', Q), ('G4', Q),
    ('G4', Q), ('F#4', H),
]
tenor = [
    ('D4', H), ('Bb3', Q),
    ('A3', Q), ('Bb3', H),
    ('A3', Q), ('A3', E), ('G3', E), ('F3', Q),
    ('E3', H), ('A3', Q),
    ('A3', E), ('Bb3', E), ('C4', Q), ('D4', Q),
    ('G3', Q), ('Bb3', E), ('C4', E), ('D4', Q),
    ('C4', H + E), ('Bb3', E),
    ('A3', DH),
    ('A3', Q), ('D4', Q), ('C#4', Q),
    ('D4', Q), ('C#4', Q), ('D4', Q),
    ('D4', H + E), ('C#4', E),
    ('A3', DH),
]
bass = [
    ('D3', E), ('E3', E), ('F3', Q), ('C#3', Q),
    ('D3', E), ('C3', E), ('Bb2', Q), ('G2', Q),
    ('A2', H), ('D3', Q),
    ('A2', DH),
    ('D3', Q), ('C3', Q), ('Bb2', Q),
    ('C3', Q), ('Bb2', E), ('A2', E), ('G2', Q),
    ('C3', DH),
    ('F2', DH),
    ('F3', E), ('E3', E), ('D3', Q), ('A2', Q),
    ('F3', Q), ('E3', Q), ('D3', Q),
    ('G2', Q), ('A2', H),
    ('D3', DH),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes) in enumerate(
        [('soprano', soprano), ('alto', alto), ('tenor', tenor), ('bass', bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(76), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Dm', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for n, d in notes:
        tr.append(mido.Message('note_on', channel=ch, note=p(n), velocity=80, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(n), velocity=0, time=d))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f08.mid')
