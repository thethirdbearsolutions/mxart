import mido

TPQ = 480
E = TPQ // 2  # eighth

# (midi pitch, length in eighths); 10 bars of 4/4 in B minor
soprano = [
    (66,2),(71,2),(73,2),(74,2),  (76,2),(73,2),(71,4),
    (74,2),(73,2),(71,2),(69,2),  (71,2),(73,2),(74,4),
    (74,2),(71,2),(76,2),(78,2),  (79,2),(78,2),(76,4),
    (76,2),(74,2),(73,2),(71,2),  (74,2),(71,2),(70,4),
    (71,2),(73,2),(74,2),(76,2),  (74,2),(73,2),(71,4),
]
alto = [
    (62,1),(64,1),(66,2),(64,2),(62,2),  (67,2),(66,1),(64,1),(62,4),
    (66,2),(66,2),(66,2),(66,2),  (64,2),(64,2),(62,4),
    (62,1),(64,1),(66,2),(67,2),(69,2),  (67,2),(69,2),(67,4),
    (69,2),(69,2),(66,2),(66,2),  (62,2),(64,2),(66,4),
    (66,2),(64,2),(66,2),(67,2),  (66,3),(64,1),(63,4),
]
tenor = [
    (59,2),(59,2),(58,2),(59,2),  (59,3),(58,1),(54,4),
    (59,2),(61,2),(62,2),(62,1),(61,1),  (59,2),(57,1),(55,1),(54,4),
    (59,1),(61,1),(63,2),(64,2),(63,2),  (59,1),(61,1),(63,2),(64,4),
    (64,2),(66,2),(64,2),(62,1),(59,1),  (57,2),(59,2),(61,4),
    (59,2),(58,2),(59,2),(59,2),  (59,3),(58,1),(54,4),
]
bass = [
    (47,1),(49,1),(50,2),(54,2),(47,2),  (52,2),(54,2),(47,4),
    (47,2),(46,2),(47,1),(49,1),(50,2),  (43,2),(45,2),(50,4),
    (55,2),(57,2),(55,2),(54,2),  (52,2),(47,2),(52,4),
    (49,2),(50,2),(46,2),(47,2),  (54,2),(55,2),(54,4),
    (50,2),(49,2),(47,2),(52,2),  (54,2),(54,1),(42,1),(47,4),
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
    for pitch, n in notes:
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=76, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=n * E))
    tr.append(mido.MetaMessage("end_of_track", time=0))

mid.save("/home/user/mxbench/model/chorale_both/f06.mid")
