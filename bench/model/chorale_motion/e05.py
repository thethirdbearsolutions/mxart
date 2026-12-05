import mido

TPQ = 480
E = TPQ // 2  # eighth
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(n):
    name, octv = n[:-1], int(n[-1])
    v = NAMES[name[0]] + (1 if name.endswith('#') else 0)
    return 12 * (octv + 1) + v


# (note, length in eighths), bar by bar
soprano = [
    ('A4', 2), ('B4', 2), ('A4', 2), ('F#4', 2),
    ('G4', 2), ('F#4', 2), ('E4', 4),
    ('F#4', 2), ('G4', 2), ('A4', 2), ('B4', 2),
    ('C#5', 2), ('B4', 2), ('A4', 4),
    ('D5', 2), ('E5', 2), ('D5', 2), ('C#5', 2),
    ('B4', 2), ('A#4', 2), ('B4', 4),
    ('F#5', 2), ('E5', 2), ('D5', 2), ('B4', 2),
    ('A4', 2), ('G4', 2), ('F#4', 2), ('E4', 2),
    ('D4', 8),
]
alto = [
    ('F#4', 2), ('G4', 1), ('F#4', 1), ('E4', 2), ('D4', 2),
    ('D4', 2), ('D4', 4), ('C#4', 2),
    ('D4', 2), ('C#4', 2), ('D4', 4),
    ('E4', 2), ('D4', 2), ('C#4', 4),
    ('F#4', 2), ('A4', 1), ('G4', 1), ('F#4', 2), ('E4', 2),
    ('D4', 2), ('E4', 2), ('D4', 4),
    ('A4', 4), ('F#4', 2), ('G4', 2),
    ('D4', 2), ('E4', 3), ('D4', 1), ('C#4', 2),
    ('A3', 8),
]
tenor = [
    ('D4', 4), ('C#4', 2), ('D4', 1), ('C#4', 1),
    ('B3', 2), ('A3', 2), ('A3', 4),
    ('A3', 4), ('A3', 2), ('F#3', 1), ('G#3', 1),
    ('A3', 2), ('G#3', 2), ('E3', 4),
    ('B3', 2), ('A3', 4), ('G3', 1), ('A3', 1),
    ('B3', 2), ('C#4', 2), ('B3', 4),
    ('A3', 2), ('C#4', 2), ('D4', 2), ('D4', 1), ('B3', 1),
    ('A3', 2), ('B3', 2), ('A3', 2), ('G3', 4),
    ('F#3', 6),
]
bass = [
    ('D3', 2), ('G3', 2), ('A3', 2), ('B3', 1), ('A3', 1),
    ('G3', 2), ('A3', 2), ('A2', 4),
    ('D3', 2), ('E3', 2), ('F#3', 2), ('B2', 2),
    ('E3', 2), ('E2', 2), ('A2', 4),
    ('B2', 2), ('C#3', 2), ('D3', 2), ('E3', 2),
    ('F#3', 2), ('F#3', 2), ('B2', 4),
    ('D3', 2), ('A3', 2), ('B3', 1), ('A3', 1), ('G3', 2),
    ('F#3', 2), ('G3', 2), ('A3', 2), ('A2', 2),
    ('D3', 8),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes, vel) in enumerate([
        ('soprano', soprano, 84), ('alto', alto, 68),
        ('tenor', tenor, 70), ('bass', bass, 76)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='D', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for n, d in notes:
        tr.append(mido.Message('note_on', channel=ch, note=p(n), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(n), velocity=0, time=d * E))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e05.mid')
