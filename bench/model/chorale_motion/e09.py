import mido

TPQ = 480
Q, E, H = 480, 240, 960
DQ = 720

# (midi pitch, duration in ticks)
soprano = [
    (70,Q),(70,Q),(72,Q),(74,Q),   (75,Q),(74,Q),(72,H),
    (74,Q),(74,Q),(72,Q),(70,Q),   (69,Q),(67,Q),(65,H),
    (69,Q),(70,Q),(72,Q),(74,Q),   (70,Q),(69,Q),(67,H),
    (70,Q),(72,Q),(74,Q),(72,Q),   (75,Q),(74,Q),(72,H),
    (74,Q),(75,Q),(77,Q),(75,Q),   (74,Q),(72,Q),(70,H),
]
alto = [
    (62,E),(63,E),(65,E),(67,E),(65,Q),(65,Q),   (63,Q),(65,Q),(65,H),
    (65,Q),(62,E),(63,E),(65,Q),(65,E),(67,E),   (65,Q),(64,Q),(60,H),
    (65,Q),(67,Q),(67,Q),(66,Q),   (67,DQ),(66,E),(62,H),
    (65,Q),(63,Q),(67,Q),(63,Q),   (67,Q),(67,E),(65,E),(63,H),
    (65,H),(65,Q),(67,Q),          (65,Q),(65,E),(63,E),(63,Q),(62,Q),
]
tenor = [
    (53,Q),(58,Q),(57,Q),(58,E),(57,E),   (55,Q),(58,H),(57,Q),
    (58,Q),(58,Q),(60,Q),(62,Q),          (60,Q),(60,E),(58,E),(57,H),
    (60,Q),(62,Q),(60,E),(58,E),(57,Q),   (55,Q),(57,Q),(58,H),
    (58,Q),(55,E),(57,E),(59,Q),(60,Q),   (60,DQ),(59,E),(60,H),
    (53,E),(55,E),(57,Q),(58,Q),(58,E),(60,E),   (58,Q),(57,Q),(53,H),
]
bass = [
    (46,E),(48,E),(50,Q),(53,Q),(46,Q),   (48,Q),(50,E),(51,E),(53,H),
    (46,E),(45,E),(43,Q),(45,Q),(46,Q),   (48,Q),(48,Q),(41,H),
    (45,Q),(43,Q),(51,Q),(50,Q),          (51,Q),(50,Q),(43,H),
    (50,Q),(51,Q),(55,Q),(56,Q),          (55,Q),(43,Q),(48,H),
    (46,Q),(48,Q),(50,Q),(51,Q),          (53,Q),(41,Q),(46,H),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [("soprano", soprano, 84), ("alto", alto, 70),
          ("tenor", tenor, 72), ("bass", bass, 78)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage("key_signature", key="Bb", time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    for pitch, dur in notes:
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=dur))
    tr.append(mido.MetaMessage("end_of_track", time=0))

mid.save("/home/user/mxbench/model/chorale_motion/e09.mid")
