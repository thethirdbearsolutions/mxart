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

# (pitch, length in quarter notes); bars separated by comments
soprano = [
    ('G#4', 1), ('A4', 1), ('B4', 1),            # 1
    ('C#5', 2), ('B4', 1),                       # 2
    ('G#4', 1), ('C#5', 1), ('A4', 1),           # 3
    ('F#4', 3),                                  # 4
    ('B4', 1), ('C#5', 1), ('D#5', 1),           # 5
    ('E5', 2), ('D#5', 1),                       # 6
    ('C#5', 1), ('B4', 1), ('A#4', 1),           # 7
    ('B4', 3),                                   # 8
    ('G#4', 1), ('A4', 1), ('B4', 1),            # 9
    ('C#5', 2), ('A4', 1),                       # 10
    ('G#4', 1), ('F#4', 2),                      # 11
    ('E4', 3),                                   # 12
]
alto = [
    ('E4', 1), ('D#4', 1), ('E4', 1),            # 1
    ('E4', 1), ('F#4', 2),                       # 2
    ('E4', 1), ('G#4', 1), ('E4', 2),            # 3 (tied into 4)
    ('D#4', 2),                                  # 4
    ('E4', 1), ('C#4', 1), ('F#4', 1),           # 5
    ('G#4', 2), ('F#4', 1),                      # 6
    ('E4', 1), ('F#4', 1), ('F#4', .5), ('E4', 1.5),  # 7 (tied into 8)
    ('D#4', 2),                                  # 8
    ('B3', 1), ('D#4', 1), ('E4', 1),            # 9
    ('E4', 2), ('D#4', 1),                       # 10
    ('E4', 2), ('D#4', 1),                       # 11
    ('B3', 3),                                   # 12
]
tenor = [
    ('B3', 3),                                   # 1
    ('A3', .5), ('B3', .5), ('C#4', .5), ('E4', .5), ('D#4', 1),  # 2
    ('B3', 1), ('E4', 1), ('C#4', 1),            # 3
    ('B3', 3),                                   # 4
    ('B3', 1), ('A#3', 1), ('B3', 1),            # 5
    ('B3', 1), ('C#4', 1), ('B3', 1),            # 6
    ('C#4', 1), ('D#4', 1), ('C#4', 1),          # 7
    ('B3', 2), ('A3', 1),                        # 8
    ('G#3', 1), ('B3', 1), ('B3', 1),            # 9
    ('A3', 2), ('B3', 1),                        # 10
    ('G#3', 1), ('C#4', .5), ('B3', .5), ('A3', 2),  # 11 (tied into 12)
    ('G#3', 2),                                  # 12
]
bass = [
    ('E3', 1), ('F#3', 1), ('G#3', 1),           # 1
    ('A3', 2), ('B3', 1),                        # 2
    ('E3', .5), ('D#3', .5), ('C#3', 1), ('F#3', 1),  # 3
    ('B2', 1), ('B3', 1), ('A3', 1),             # 4
    ('G#3', 1), ('F#3', 1), ('B2', 1),           # 5
    ('E3', .5), ('D#3', .5), ('C#3', 1), ('D#3', 1),  # 6
    ('E3', 1), ('F#3', 1), ('F#2', 1),           # 7
    ('B2', 3),                                   # 8
    ('E3', 1), ('F#3', 1), ('G#3', 1),           # 9
    ('A3', .5), ('G#3', .5), ('F#3', 1), ('B2', 1),   # 10
    ('C#3', .5), ('B2', .5), ('A2', 1), ('B2', 1),    # 11
    ('E3', 3),                                   # 12
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 68),
          ('tenor', tenor, 70), ('bass', bass, 78)]
BAR = 3 * TPQ
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='E', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(84), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    events = []  # (tick, order, message kind, pitch)
    t = 0
    for nm, ln in notes:
        d = int(round(ln * TPQ))
        events.append((t, 1, 'note_on', p(nm)))
        events.append((t + d, 0, 'note_off', p(nm)))
        t += d
    if ch == 0:
        # gentle broadening into the final cadence
        events.append((10 * BAR, 2, 'tempo', 76))
        events.append((11 * BAR, 2, 'tempo', 66))
    events.sort(key=lambda e: (e[0], e[1]))
    last = 0
    for tick, _, kind, val in events:
        if kind == 'tempo':
            tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(val), time=tick - last))
        else:
            tr.append(mido.Message(kind, channel=ch, note=val,
                                   velocity=vel if kind == 'note_on' else 0, time=tick - last))
        last = tick
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e15.mid')
