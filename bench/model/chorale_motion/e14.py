import mido

TPQ = 480
E = TPQ // 2  # eighth

STEP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in '#b':
        acc += 1 if rest[0] == '#' else -1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + STEP[letter] + acc


# durations in eighth notes (0.5 = sixteenth); bars separated by '|'
soprano = """
F#4 2 G#4 2 A4 2 B4 2 | A4 2 G#4 2 F#4 4 |
A4 2 B4 2 C#5 2 D5 2 | C#5 2 B4 2 A4 4 |
C#5 2 C#5 2 D5 2 C#5 2 | B4 2 A4 2 G#4 4 |
E5 2 D5 2 C#5 2 B4 2 | A4 2 G#4 2 F#4 4
"""
alto = """
C#4 1 D4 1 C#4 2 C#4 2 F#4 2 | F#4 2 E#4 2 C#4 4 |
E4 2 E4 1 D4 1 C#4 2 D4 2 | E4 2 F#4 1 E4 0.5 D4 0.5 C#4 4 |
A4 2 A4 1 G#4 1 F#4 2 F#4 2 | F#4 1 G#4 1 F#4 4 E#4 2 |
A4 1 G#4 1 F#4 2 F#4 1 E4 1 D4 2 | B#3 2 C#4 1 B3 1 A#3 4
"""
tenor = """
A3 2 B3 2 A3 1 G#3 1 F#3 2 | A3 2 G#3 1 B3 1 A3 4 |
C#4 2 B3 2 A3 1 G#3 1 F#3 2 | A3 3 G#3 1 A3 4 |
C#4 2 C#4 2 A3 1 B3 1 C#4 2 | D4 2 D#4 2 C#4 4 |
C#4 2 B3 2 A3 1 G#3 1 F#3 2 | F#3 2 G#3 1 E#3 1 F#3 4
"""
bass = """
F#3 2 E#3 2 F#3 1 E3 1 D3 2 | C#3 4 F#2 4 |
A2 2 G#2 2 A2 2 B2 2 | C#3 2 D3 1 E3 1 A2 4 |
F#3 2 F#3 1 E3 1 D3 2 A2 2 | B2 2 B#2 2 C#3 4 |
A2 2 B2 2 C#3 2 D3 2 | D#3 2 E#3 1 C#3 1 F#2 4
"""

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 70),
          ('tenor', tenor, 70), ('bass', bass, 78)]

for ch, (name, text, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='F#m', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    toks = text.replace('|', ' ').split()
    for i in range(0, len(toks), 2):
        note = p(toks[i])
        dur = int(float(toks[i + 1]) * E)
        tr.append(mido.Message('note_on', channel=ch, note=note, velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=note, velocity=0, time=dur))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_motion/e14.mid')
