import mido

TPQ = 480
Q, E, H = 480, 240, 960
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == 'b':
        acc, rest = -1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc


soprano = [
    ('G4', Q), ('Ab4', Q), ('Bb4', Q), ('Eb5', Q),
    ('D5', Q), ('C5', Q), ('Bb4', H),
    ('Bb4', Q), ('Ab4', Q), ('G4', Q), ('C5', Q),
    ('Bb4', Q), ('Ab4', Q), ('G4', H),
    ('C5', Q), ('D5', Q), ('Eb5', Q), ('D5', Q),
    ('C5', Q), ('B4', Q), ('C5', H),
    ('Ab4', Q), ('Bb4', Q), ('C5', Q), ('Ab4', Q),
    ('G4', Q), ('F4', Q), ('Eb4', H),
]
alto = [
    ('Eb4', Q), ('D4', Q), ('Eb4', E), ('F4', E), ('G4', Q),
    ('G4', Q), ('A4', Q), ('F4', H),
    ('Eb4', Q), ('D4', Q), ('Eb4', E), ('D4', E), ('C4', Q),
    ('Eb4', Q), ('D4', E), ('C4', E), ('Bb3', H),
    ('C4', Q), ('B3', Q), ('C4', Q), ('D4', Q),
    ('Eb4', Q), ('D4', Q), ('Eb4', H),
    ('Eb4', Q), ('Eb4', E), ('D4', E), ('Eb4', Q), ('C4', E), ('D4', E),
    ('Eb4', Q), ('D4', E), ('C4', E), ('Bb3', H),
]
tenor = [
    ('Bb3', H), ('Bb3', Q), ('C4', Q),
    ('D4', Q), ('Eb4', H), ('D4', Q),
    ('G3', Q), ('F3', Q), ('Eb3', Q), ('F3', Q),
    ('G3', Q), ('F3', Q), ('G3', H),
    ('G3', Q), ('F3', Q), ('G3', Q), ('Ab3', E), ('Bb3', E),
    ('C4', Q), ('G3', Q), ('G3', H),
    ('C4', Q), ('Bb3', Q), ('G3', Q), ('Ab3', Q),
    ('Bb3', Q), ('Ab3', Q), ('G3', H),
]
bass = [
    ('Eb3', Q), ('F3', Q), ('G3', E), ('Eb3', E), ('C3', Q),
    ('Bb2', E), ('D3', E), ('F3', Q), ('Bb2', H),
    ('Eb3', Q), ('Bb2', Q), ('C3', E), ('Bb2', E), ('Ab2', Q),
    ('Bb2', Q), ('Bb2', Q), ('Eb3', H),
    ('Eb3', Q), ('D3', Q), ('C3', E), ('Eb3', E), ('F3', Q),
    ('G3', Q), ('G2', Q), ('C3', Q), ('Bb2', Q),
    ('Ab2', Q), ('G2', Q), ('C3', E), ('Eb3', E), ('F3', Q),
    ('Bb2', Q), ('Bb2', Q), ('Eb3', H),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes) in enumerate(
        [('soprano', soprano), ('alto', alto), ('tenor', tenor), ('bass', bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Eb', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for n, d in notes:
        tr.append(mido.Message('note_on', channel=ch, note=p(n), velocity=80, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(n), velocity=0, time=d))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f11.mid')
