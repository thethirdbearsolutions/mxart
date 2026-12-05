import mido

TPQ = 480
Q, E, H, DQ = 480, 240, 960, 720
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == '#':
        acc, rest = 1, rest[1:]
    elif rest[0] == 'b':
        acc, rest = -1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc


soprano = [
    ('A4', Q), ('B4', Q), ('C5', Q), ('D5', Q),
    ('C5', Q), ('B4', Q), ('A4', H),
    ('C5', Q), ('B4', Q), ('C5', Q), ('D5', Q),
    ('E5', Q), ('D5', Q), ('C5', H),
    ('E5', Q), ('D5', Q), ('C5', Q), ('B4', Q),
    ('C5', Q), ('D5', Q), ('E5', H),
    ('E5', Q), ('F5', Q), ('E5', Q), ('D5', Q),
    ('C5', Q), ('B4', Q), ('A4', H),
]
alto = [
    ('E4', Q), ('E4', Q), ('E4', Q), ('D4', Q),
    ('E4', Q), ('E4', E), ('D4', E), ('C4', H),
    ('E4', Q), ('G4', Q), ('G4', Q), ('A4', Q),
    ('G4', Q), ('G4', E), ('F4', E), ('E4', H),
    ('G4', Q), ('G4', Q), ('A4', Q), ('E4', Q),
    ('E4', Q), ('A4', Q), ('A4', Q), ('G#4', Q),
    ('A4', Q), ('A4', E), ('B4', E), ('C5', E), ('B4', E), ('A4', Q),
    ('A4', DQ), ('G#4', E), ('E4', H),
]
tenor = [
    ('C4', Q), ('D4', Q), ('C4', E), ('B3', E), ('A3', Q),
    ('A3', Q), ('G#3', Q), ('A3', H),
    ('C4', Q), ('D4', Q), ('C4', E), ('B3', E), ('A3', Q),
    ('C4', Q), ('B3', Q), ('C4', H),
    ('C4', Q), ('D4', Q), ('E4', Q), ('E4', E), ('D4', E),
    ('C4', E), ('B3', E), ('A3', Q), ('B3', H),
    ('C4', Q), ('D4', Q), ('E4', Q), ('F4', Q),
    ('E4', Q), ('D4', Q), ('C#4', H),
]
bass = [
    ('A3', Q), ('G#3', Q), ('A3', E), ('G3', E), ('F3', Q),
    ('E3', Q), ('E3', Q), ('A2', H),
    ('A3', Q), ('G3', E), ('F3', E), ('E3', Q), ('F3', Q),
    ('G3', Q), ('G3', Q), ('C3', H),
    ('C3', Q), ('B2', Q), ('A2', Q), ('G#2', Q),
    ('A2', E), ('G2', E), ('F2', Q), ('E2', H),
    ('A2', Q), ('D3', Q), ('C3', Q), ('D3', Q),
    ('E3', Q), ('E2', Q), ('A2', H),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 70), ('tenor', tenor, 70), ('bass', bass, 78)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(72), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Am', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for n, d in notes:
        tr.append(mido.Message('note_on', channel=ch, note=p(n), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(n), velocity=0, time=d))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f02.mid')
