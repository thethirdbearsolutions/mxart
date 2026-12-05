import mido

TPQ = 480
E = TPQ // 2  # eighth note

# (midi pitch, length in eighths); every bar sums to 8 eighths
soprano = [
    (67,2),(67,2),(68,2),(67,2),   (65,2),(63,2),(62,4),
    (63,2),(65,2),(67,2),(68,2),   (67,2),(65,2),(63,4),
    (70,2),(72,2),(74,2),(75,2),   (74,2),(72,2),(71,4),
    (72,2),(68,2),(67,2),(65,2),   (63,2),(62,2),(60,4),
]
alto = [
    (63,2),(63,2),(62,2),(62,2),   (62,2),(60,4),(59,2),
    (58,2),(58,4),(60,1),(62,1),   (63,2),(62,2),(58,4),
    (63,2),(63,2),(65,2),(63,2),   (65,2),(65,2),(67,2),(65,2),
    (63,2),(62,2),(63,2),(61,2),   (60,3),(59,1),(55,4),
]
tenor = [
    (55,2),(60,4),(59,2),          (59,2),(55,2),(55,4),
    (55,2),(56,2),(55,2),(53,2),   (55,2),(56,2),(55,4),
    (55,2),(56,2),(55,2),(55,2),   (56,1),(58,1),(60,2),(62,4),
    (60,2),(58,3),(55,1),(56,2),   (55,2),(55,1),(53,1),(52,4),
]
bass = [
    (48,1),(50,1),(51,2),(53,2),(55,2),   (55,2),(48,2),(43,4),
    (51,2),(50,2),(51,1),(48,1),(44,2),   (46,2),(46,2),(51,4),
    (51,1),(50,1),(48,2),(47,2),(48,2),   (53,2),(56,2),(55,4),
    (48,2),(46,2),(51,2),(53,2),          (55,2),(43,2),(48,4),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [("soprano", soprano, 76), ("alto", alto, 64),
          ("tenor", tenor, 64), ("bass", bass, 70)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('track_name', name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage('key_signature', key='Cm', time=0))
    tr.append(mido.Message('program_change', channel=ch, program=19, time=0))
    for pitch, n in notes:
        tr.append(mido.Message('note_on', channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message('note_off', channel=ch, note=pitch, velocity=0, time=n * E))
    tr.append(mido.MetaMessage('end_of_track', time=0))

mid.save('/home/user/mxbench/model/chorale_both/f12.mid')
