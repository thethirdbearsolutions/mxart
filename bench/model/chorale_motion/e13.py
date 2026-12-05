import mido

TPQ = 480
Q, E, H, DQ = 1.0, 0.5, 2.0, 1.5
PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pitch(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + PC[letter] + acc


soprano = [
    ('A4', Q), ('B4', Q), ('C#5', Q), ('E5', Q),
    ('D5', Q), ('C#5', Q), ('B4', H),
    ('C#5', Q), ('B4', Q), ('E5', Q), ('F#5', Q),
    ('E5', Q), ('D#5', Q), ('E5', H),
    ('E5', Q), ('D5', Q), ('C#5', Q), ('B4', Q),
    ('A4', Q), ('G#4', Q), ('F#4', H),
    ('A4', Q), ('B4', Q), ('C#5', Q), ('D5', Q),
    ('E5', Q), ('D5', Q), ('C#5', H),
    ('F#5', Q), ('E5', Q), ('D5', Q), ('C#5', Q),
    ('B4', H), ('A4', H),
]
alto = [
    ('E4', Q), ('E4', Q), ('E4', E), ('F#4', E), ('G#4', Q),
    ('B4', Q), ('A4', Q), ('A4', DQ), ('G#4', E),
    ('A4', Q), ('G#4', Q), ('A4', Q), ('A4', Q),
    ('G#4', Q), ('F#4', Q), ('E4', H),
    ('A4', Q), ('B4', Q), ('A4', Q), ('G#4', Q),
    ('F#4', DQ), ('E#4', E), ('C#4', H),
    ('F#4', Q), ('G#4', Q), ('A4', Q), ('A4', Q),
    ('A4', Q), ('G#4', Q), ('E4', H),
    ('A4', Q), ('A4', Q), ('B4', Q), ('A4', Q),
    ('A4', DQ), ('G#4', E), ('E4', H),
]
tenor = [
    ('C#4', Q), ('B3', Q), ('A3', Q), ('B3', E), ('D4', E),
    ('E4', Q), ('E4', Q), ('F#4', Q), ('E4', Q),
    ('E4', Q), ('E4', Q), ('E4', Q), ('C#4', Q),
    ('B3', Q), ('A3', DQ), ('G#3', E), ('G#3', E), ('B3', E),
    ('E4', Q), ('F#4', Q), ('F#4', Q), ('C#4', Q),
    ('C#4', E), ('B3', E), ('C#4', Q), ('A3', Q), ('A3', E), ('B3', E),
    ('C#4', Q), ('E4', Q), ('E4', Q), ('D4', Q),
    ('C#4', Q), ('B3', DQ), ('A3', E), ('A3', Q),
    ('D4', Q), ('E4', Q), ('F#4', Q), ('F#4', Q),
    ('F#4', Q), ('E4', E), ('D4', E), ('C#4', H),
]
bass = [
    ('A3', Q), ('G#3', Q), ('A3', Q), ('E3', Q),
    ('G#3', Q), ('A3', E), ('F#3', E), ('D3', Q), ('E3', Q),
    ('A3', E), ('F#3', E), ('E3', Q), ('C#3', Q), ('F#3', Q),
    ('B3', Q), ('B2', Q), ('E3', H),
    ('C#3', Q), ('B2', E), ('D3', E), ('F#3', Q), ('E#3', Q),
    ('F#3', Q), ('C#3', Q), ('F#2', H),
    ('F#3', Q), ('E3', Q), ('A2', E), ('C#3', E), ('B2', Q),
    ('E3', Q), ('E2', Q), ('A2', Q), ('A2', E), ('C#3', E),
    ('D3', Q), ('C#3', Q), ('B2', Q), ('F#3', E), ('E3', E),
    ('D3', Q), ('E3', Q), ('A2', H),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 88), ('alto', alto, 72),
          ('tenor', tenor, 74), ('bass', bass, 82)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(72), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='A', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for n, d in notes:
        p = pitch(n)
        ticks = int(d * TPQ)
        tr.append(mido.Message('note_on', channel=ch, note=p, velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p, velocity=0, time=ticks))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e13.mid')
