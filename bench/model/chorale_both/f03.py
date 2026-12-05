import mido

TPQ = 480
E = TPQ // 2  # eighth note

N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    if rest[0] == '#':
        acc, rest = 1, rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc


# (pitch, length in eighths); a length that crosses a barline is a tie
soprano = [
    ('G4', 2), ('A4', 2), ('B4', 2),
    ('C5', 2), ('B4', 2), ('A4', 2),
    ('B4', 1), ('C5', 1), ('D5', 2), ('C5', 2),
    ('B4', 2), ('A4', 4),
    ('B4', 2), ('C5', 2), ('D5', 2),
    ('E5', 2), ('D5', 2), ('C#5', 2),
    ('D5', 2), ('E5', 4),
    ('D5', 6),
    ('D5', 2), ('E5', 2), ('F#5', 2),
    ('G5', 1), ('F#5', 1), ('E5', 2), ('D5', 2),
    ('C5', 2), ('B4', 2), ('A4', 2),
    ('G4', 6),
]

alto = [
    ('D4', 4), ('D4', 2),
    ('E4', 1), ('F#4', 1), ('G4', 2), ('D4', 2),
    ('G4', 4), ('G4', 5), ('F#4', 3),
    ('G4', 4), ('A4', 2),
    ('G4', 4), ('E4', 2),
    ('D4', 2), ('D4', 3), ('C#4', 1),
    ('D4', 4), ('F#4', 2),
    ('G4', 4), ('A4', 2),
    ('G4', 2), ('G4', 1), ('A4', 1), ('G4', 2),
    ('G4', 4), ('F#4', 2),
    ('D4', 6),
]

tenor = [
    ('B3', 2), ('A3', 2), ('G3', 2),
    ('G3', 4), ('A3', 2),
    ('D4', 2), ('D4', 2), ('E4', 2),
    ('D4', 2), ('D4', 4),
    ('D4', 2), ('C4', 1), ('B3', 1), ('A3', 2),
    ('B3', 2), ('B3', 2), ('A3', 2),
    ('A3', 2), ('B3', 2), ('A3', 1), ('G3', 3),
    ('F#3', 2), ('A3', 2),
    ('B3', 2), ('C4', 4),
    ('B3', 2), ('C4', 2), ('D4', 2),
    ('E4', 2), ('D4', 2), ('D4', 1), ('C4', 3),
    ('B3', 4),
]

bass = [
    ('G3', 2), ('F#3', 2), ('G3', 1), ('E3', 1),
    ('C3', 2), ('E3', 2), ('F#3', 2),
    ('G3', 1), ('A3', 1), ('B3', 2), ('A3', 2),
    ('D3', 2), ('D3', 4),
    ('G3', 2), ('E3', 2), ('F#3', 2),
    ('E3', 1), ('F#3', 1), ('G3', 4),
    ('F#3', 2), ('G3', 2), ('A3', 1), ('A2', 1),
    ('D3', 4), ('D3', 2),
    ('G3', 1), ('F#3', 1), ('E3', 2), ('D3', 2),
    ('E3', 2), ('C3', 2), ('B2', 2),
    ('C3', 2), ('D3', 2), ('D3', 2),
    ('G2', 6),
]

BAR = 3 * TPQ
mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)

voices = [('soprano', soprano, 76), ('alto', alto, 64),
          ('tenor', tenor, 64), ('bass', bass, 70)]

for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=3, denominator=4,
                                   clocks_per_click=24, notated_32nd_notes_per_beat=8, time=0))
        tr.append(mido.MetaMessage('key_signature', key='G', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(84), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    t = 0
    for name_, d in notes:
        dur = d * E
        # gentle broadening over the final cadence (soprano track carries tempo)
        if ch == 0 and t == 10 * BAR:
            tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(74), time=0))
        if ch == 0 and t == 11 * BAR:
            tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.Message('note_on', channel=ch, note=p(name_), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=p(name_), velocity=0, time=dur))
        t += dur
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f03.mid')
