import mido

TPQ = 480
E = TPQ // 2  # eighth

# (midi pitch, length in eighths), bar by bar
soprano = [
    (66,2),(71,2),(73,2),(74,2),
    (76,2),(74,2),(73,4),
    (74,2),(76,2),(78,2),(76,2),
    (74,2),(73,2),(74,4),
    (69,2),(71,2),(73,2),(74,2),
    (73,2),(71,2),(69,4),
    (74,2),(76,2),(78,2),(79,2),
    (78,2),(76,2),(78,4),
    (71,2),(73,2),(74,2),(76,2),
    (74,2),(73,2),(71,4),
]
alto = [
    (62,1),(64,1),(66,2),(66,2),(66,2),
    (64,2),(66,2),(66,4),
    (66,2),(69,2),(69,2),(67,2),
    (66,2),(67,2),(66,4),
    (66,2),(64,2),(69,2),(69,2),
    (69,2),(68,2),(64,4),
    (66,2),(67,2),(66,2),(71,2),
    (71,2),(71,4),(70,2),
    (66,2),(66,2),(66,2),(64,2),
    (66,2),(66,1),(64,1),(63,4),
]
tenor = [
    (59,2),(59,2),(58,2),(59,2),
    (59,2),(59,4),(58,2),
    (59,2),(64,2),(62,1),(61,1),(59,2),
    (62,2),(64,2),(62,4),
    (61,2),(59,2),(64,2),(62,2),
    (64,2),(62,4),(61,2),
    (59,2),(58,2),(59,2),(59,1),(61,1),
    (62,2),(64,2),(61,4),
    (62,2),(61,2),(59,2),(59,2),
    (59,3),(58,1),(54,4),
]
bass = [
    (47,1),(49,1),(50,2),(54,1),(52,1),(50,2),
    (55,2),(54,2),(42,4),
    (47,2),(49,2),(50,1),(54,1),(55,2),
    (57,2),(45,2),(50,4),
    (54,2),(56,2),(57,1),(56,1),(54,2),
    (52,2),(40,2),(45,4),
    (50,2),(49,2),(50,2),(52,2),
    (47,1),(45,1),(43,2),(42,4),
    (47,2),(46,2),(47,1),(45,1),(43,2),
    (42,4),(47,4),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes) in enumerate(
        [("soprano", soprano), ("alto", alto), ("tenor", tenor), ("bass", bass)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage("key_signature", key="Bm", time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    vel = 78 if ch in (0, 3) else 68
    for pitch, length in notes:
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=length * E))
    tr.append(mido.MetaMessage("end_of_track", time=0))

mid.save("/home/user/mxbench/model/chorale_motion/e06.mid")
