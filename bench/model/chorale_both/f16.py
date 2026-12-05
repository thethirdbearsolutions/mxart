import mido

TPQ = 480
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pitch(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] in 'b#':
        acc += -1 if rest[0] == 'b' else 1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + NOTE[letter] + acc


# Each voice: list of bars, each bar a string of "note:beats" tokens.
soprano = [
    "C5:1 Db5:1 C5:1 Bb4:1",
    "Ab4:1 Bb4:1 C5:2",
    "Eb5:1 Db5:1 C5:1 Bb4:1",
    "C5:1 Bb4:1 Ab4:2",
    "Ab4:1 Bb4:1 C5:1 Db5:1",
    "Eb5:1 Db5:1 C5:2",
    "C5:1 F5:1 Eb5:1 C5:1",
    "Db5:1 Bb4:1 Ab4:1 G4:1",
    "F4:1 G4:1 Ab4:1 G4:1",
    "F4:4",
]
alto = [
    "F4:2 F4:1 E4:1",
    "F4:1 F4:2 E4:1",
    "Eb4:1 F4:1 F4:.5 G4:.5 F4:1",
    "Eb4:1 Eb4:.5 Db4:.5 C4:2",
    "F4:1 Eb4:2 F4:1",
    "Ab4:1 F4:1 E4:2",
    "F4:1 Ab4:1 G4:1 Eb4:1",
    "F4:1 G4:1 F4:1.5 E4:.5",
    "F4:2 F4:1 E4:1",
    "C4:4",
]
tenor = [
    "Ab3:1 Ab3:.5 Bb3:.5 Ab3:.5 Bb3:.5 C4:1",
    "C4:1 Bb3:1 G3:2",
    "C4:1 Bb3:1 Ab3:2",
    "Ab3:1 G3:1 Ab3:2",
    "C4:1 Db4:1 C4:1 Ab3:1",
    "C4:1 Bb3:.5 Ab3:.5 G3:2",
    "Ab3:1 Db4:2 C4:1",
    "Ab3:1 Db4:1 C4:1 Bb3:1",
    "Ab3:1 Db4:1 C4:1.5 Bb3:1.5",
    "A3:3",
]
bass = [
    "F3:1 Db3:1 F3:1 G3:1",
    "Ab3:.5 F3:.5 Db3:1 C3:2",
    "Ab2:.5 C3:.5 Db3:.5 Eb3:.5 F3:.5 Eb3:.5 Db3:1",
    "Eb3:2 Ab2:2",
    "F3:1 G3:1 Ab3:.5 Eb3:.5 Db3:1",
    "Ab2:1 Bb2:1 C3:2",
    "F3:.5 Eb3:.5 Db3:1 Eb3:.5 F3:.25 G3:.25 Ab3:1",
    "Ab3:.5 G3:.5 Bb2:1 C3:2",
    "Db3:.5 C3:.5 Bb2:1 C3:2",
    "F2:4",
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, voice) in enumerate(
        [('soprano', soprano), ('alto', alto), ('tenor', tenor), ('bass', bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Fm', time=0))
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(63), time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    vel = 78 if ch == 0 else 66
    for tok in " ".join(voice).split():
        n, d = tok.split(':')
        ticks = int(round(float(d) * TPQ))
        tr.append(mido.Message('note_on', channel=ch, note=pitch(n), velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=pitch(n), velocity=0, time=ticks))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f16.mid')
