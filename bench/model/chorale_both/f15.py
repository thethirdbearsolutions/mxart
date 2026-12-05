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

# (note, length in quarter notes), bar by bar
soprano = [
    ('G#4', 1), ('A4', 1), ('B4', 1),
    ('C#5', 1), ('B4', 1), ('A4', 1),
    ('G#4', 1), ('A4', 1), ('G#4', 1),
    ('F#4', 3),
    ('G#4', 1), ('B4', 1), ('C#5', 1),
    ('D#5', 1), ('E5', 1), ('C#5', 1),
    ('B4', 2), ('A#4', 1),
    ('B4', 3),
    ('E5', 1), ('D#5', 1), ('E5', 1),
    ('C#5', 1), ('B4', 1), ('A4', 1),
    ('G#4', 1), ('F#4', 2),
    ('E4', 3),
]
alto = [
    ('E4', 1), ('D#4', 1), ('E4', .5), ('F#4', .5),
    ('E4', 1), ('F#4', .5), ('E4', .5), ('D#4', 1),
    ('E4', 1), ('E4', .5), ('F#4', .5), ('E4', 1),
    ('E4', 1), ('D#4', 2),
    ('E4', 1), ('F#4', 1), ('E4', 1),
    ('F#4', 1), ('G#4', 2),
    ('F#4', 2), ('E4', 1),
    ('D#4', 3),
    ('E4', 1), ('F#4', 1), ('E4', 1),
    ('F#4', 1), ('D#4', 2),
    ('E4', 1), ('C#4', 1), ('D#4', 1),
    ('B3', 3),
]
tenor = [
    ('B3', 1), ('B3', 1), ('B3', 1),
    ('G#3', 1), ('B3', 2),
    ('B3', 1), ('C#4', 1), ('B3', 1),
    ('B3', 3),
    ('B3', 1), ('B3', .5), ('A3', .5), ('G#3', 1),
    ('B3', 2), ('C#4', 1),
    ('D#4', 1), ('D#4', .5), ('B3', .5), ('C#4', 1),
    ('B3', 2), ('A3', 1),
    ('G#3', 1), ('B3', 2),
    ('A3', 1), ('A3', .5), ('G#3', .5), ('F#3', 1),
    ('E3', 1), ('F#3', 1), ('F#3', .5), ('A3', 1.5),
    ('G#3', 2),
]
bass = [
    ('E3', 1), ('F#3', 1), ('G#3', 1),
    ('C#3', 1), ('D#3', 1), ('B2', 1),
    ('E3', 1), ('A3', 1), ('E3', 1),
    ('B2', 3),
    ('E3', 1), ('D#3', 1), ('C#3', 1),
    ('B2', 1), ('E3', 2),
    ('F#3', 2), ('F#2', 1),
    ('B2', 3),
    ('C#3', 1), ('B2', 1), ('G#2', 1),
    ('A2', 1), ('B2', 2),
    ('C#3', 1), ('A2', 1), ('B2', 1),
    ('E2', 3),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 68), ('tenor', tenor, 70), ('bass', bass, 78)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(76), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='E', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for nm, ql in notes:
        t = int(round(ql * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=p(nm), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(nm), velocity=0, time=t))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f15.mid')
