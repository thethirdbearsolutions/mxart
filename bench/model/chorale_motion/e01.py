import mido

TPQ = 480
E = TPQ // 2  # eighth
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == '#':
        acc, rest = 1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc

# (pitch, length in eighths); one line per bar
soprano = [
    ('G4', 2), ('C5', 2), ('B4', 2), ('A4', 2),
    ('G4', 2), ('F4', 2), ('E4', 4),
    ('E4', 2), ('A4', 2), ('G4', 2), ('C5', 2),
    ('B4', 2), ('A4', 2), ('G4', 4),
    ('C5', 2), ('D5', 2), ('E5', 2), ('D5', 2),
    ('C5', 2), ('B4', 2), ('A4', 4),
    ('F4', 2), ('G4', 2), ('A4', 2), ('D5', 2),
    ('C5', 2), ('B4', 2), ('C5', 4),
]
alto = [
    ('E4', 4), ('E4', 2), ('D4', 2),
    ('E4', 2), ('D4', 3), ('C4', 3),
    ('C4', 2), ('D4', 3), ('C4', 1), ('D4', 2),
    ('D4', 2), ('E4', 1), ('F#4', 1), ('D4', 4),
    ('E4', 2), ('F4', 2), ('E4', 2), ('F4', 2),
    ('E4', 2), ('D4', 2), ('C4', 4),
    ('C4', 1), ('D4', 1), ('E4', 1), ('D4', 1), ('C4', 2), ('D4', 2),
    ('E4', 2), ('F4', 3), ('E4', 3),
]
tenor = [
    ('G3', 2), ('A3', 2), ('G3', 2), ('A3', 1), ('B3', 1),
    ('C4', 3), ('B3', 1), ('G3', 4),
    ('A3', 1), ('G3', 1), ('F3', 2), ('G3', 2), ('A3', 2),
    ('B3', 2), ('C4', 3), ('B3', 3),
    ('A3', 2), ('G3', 2), ('C4', 1), ('B3', 1), ('A3', 2),
    ('A3', 3), ('G#3', 1), ('A3', 4),
    ('A3', 1), ('B3', 1), ('C4', 1), ('B3', 1), ('A3', 2), ('A3', 2),
    ('C4', 2), ('D4', 2), ('C4', 2), ('G3', 2),
]
bass = [
    ('C3', 1), ('B2', 1), ('A2', 2), ('E3', 2), ('F3', 2),
    ('G3', 2), ('G2', 2), ('C3', 4),
    ('A2', 2), ('D3', 2), ('E3', 2), ('F#3', 2),
    ('G3', 2), ('C3', 1), ('D3', 1), ('G2', 4),
    ('A2', 2), ('B2', 2), ('C3', 2), ('D3', 2),
    ('E3', 2), ('E2', 2), ('A2', 4),
    ('F3', 2), ('E3', 2), ('F3', 2), ('F#3', 2),
    ('G3', 2), ('G2', 2), ('C3', 4),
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
        tr.append(mido.MetaMessage('key_signature', key='C', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for pitch, length in notes:
        tr.append(mido.Message('note_on', channel=ch, note=p(pitch), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(pitch), velocity=0, time=length * E))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e01.mid')
