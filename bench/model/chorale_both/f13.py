import mido

TPQ = 480
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

def p(name):
    letter, rest = name[0], name[1:]
    acc = 0
    while rest[0] == '#':
        acc += 1
        rest = rest[1:]
    return 12 * (int(rest) + 1) + N[letter] + acc

# each voice: list of bars, each bar a list of (note, beats)
soprano = [
    [('A4', 1), ('B4', 1), ('C#5', 1), ('A4', 1)],
    [('D5', 1), ('C#5', 1), ('B4', 2)],
    [('E5', 1), ('C#5', 1), ('D#5', 1), ('E5', 1)],
    [('F#5', 1), ('F#5', 1), ('E5', 2)],
    [('E5', 1), ('D5', 1), ('C#5', 1), ('B4', 1)],
    [('A4', 1), ('G#4', 1), ('A4', 2)],
    [('B4', 1), ('C#5', 1), ('D5', 1), ('E5', 1)],
    [('D5', 1), ('C#5', .5), ('B4', .5), ('A4', 2)],
]
alto = [
    [('E4', 2), ('E4', 1), ('F#4', 1)],
    [('A4', 1), ('A4', 1), ('G#4', 2)],
    [('A4', .5), ('G#4', .5), ('A4', 1), ('B4', 1), ('B4', 1)],
    [('C#5', 1), ('B4', .5), ('A4', .5), ('G#4', 2)],
    [('A4', 1), ('G#4', 1), ('A4', 1), ('F#4', 1)],
    [('F#4', 1.5), ('E#4', .5), ('F#4', 2)],
    [('E4', 1), ('E4', 1), ('F#4', 1), ('A4', 1)],
    [('A4', 1.5), ('G#4', .5), ('E4', 2)],
]
tenor = [
    [('C#4', 1), ('B3', 1), ('A3', .5), ('B3', .5), ('C#4', 1)],
    [('F#4', 1), ('E4', 1), ('E4', 2)],
    [('E4', 1), ('F#4', 1), ('F#4', 1), ('E4', 1)],
    [('E4', 1.5), ('D#4', .5), ('E4', 2)],
    [('C#4', .5), ('D4', .5), ('E4', 1), ('E4', 1), ('B3', 1)],
    [('C#4', 1), ('C#4', .5), ('B3', .5), ('A3', 2)],
    [('D4', 1), ('C#4', 1), ('A3', 1), ('E4', 1)],
    [('F#4', 1), ('E4', .5), ('D4', .5), ('C#4', 2)],
]
bass = [
    [('A3', 1), ('G#3', 1), ('A3', .5), ('G#3', .5), ('F#3', .5), ('E3', .5)],
    [('D3', 1), ('E3', 1), ('E3', 2)],
    [('C#3', 1), ('F#3', 1), ('B2', .5), ('A2', .5), ('G#2', 1)],
    [('A2', 1), ('B2', 1), ('E3', 2)],
    [('A2', 1), ('B2', 1), ('A2', .5), ('C#3', .5), ('D3', 1)],
    [('C#3', 1), ('C#3', 1), ('F#3', 2)],
    [('G#3', 1), ('A3', 1), ('F#3', .5), ('D3', .5), ('C#3', 1)],
    [('D3', 1), ('E3', 1), ('A2', 2)],
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [('soprano', soprano, 84), ('alto', alto, 70), ('tenor', tenor, 70), ('bass', bass, 78)]
for ch, (name, bars, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='A', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for bar in bars:
        for note, beats in bar:
            d = int(round(beats * TPQ))
            tr.append(mido.Message('note_on', channel=ch, note=p(note), velocity=vel, time=0))
            tr.append(mido.Message('note_off', channel=ch, note=p(note), velocity=0, time=d))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f13.mid')
