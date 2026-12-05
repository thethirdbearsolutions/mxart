import mido

TPQ = 480
OUT = "/home/user/mxbench/model/chorale_both/f14.mid"

# (midi pitch, length in quarter notes); 10 bars of 4/4, F# minor
soprano = [
    (73,1),(73,1),(74,1),(73,1),   (71,1),(69,1),(68,2),
    (69,1),(71,1),(73,1),(74,1),   (73,1),(71,1),(69,2),
    (73,1),(76,1),(78,1),(76,1),   (74,1),(73,1),(71,2),
    (74,1),(76,1),(73,1),(74,1),   (73,1),(71,1),(69,2),
    (69,1),(71,1),(73,1),(71,1),   (69,1),(68,1),(66,2),
]
alto = [
    (69,1),(69,.5),(68,.5),(66,1),(69,1),   (68,1),(66,1),(65,2),
    (66,1),(68,1),(69,1),(71,1),            (69,1),(68,1),(64,2),
    (69,1),(69,1),(69,1),(66,1),            (66,1),(66,.5),(64,.5),(62,2),
    (69,1),(69,.5),(71,.5),(69,1),(69,1),   (68,1),(65,1),(66,2),
    (66,1),(65,1),(66,1),(67,1),            (66,1),(65,1),(61,2),
]
tenor = [
    (66,1),(66,1),(62,.5),(64,.5),(66,.5),(64,.5),   (62,1),(61,1),(61,2),
    (61,1),(64,1),(64,1),(66,1),                     (64,1),(64,.5),(62,.5),(61,2),
    (66,1),(64,1),(62,1),(61,1),                     (59,1.5),(58,.5),(59,2),
    (66,1),(64,1),(66,1),(66,1),                     (66,.5),(65,.5),(61,1),(57,1.5),(59,.5),
    (61,1),(62,1),(61,1),(62,1),                     (61,1),(61,.5),(59,.5),(59,1),(58,1),
]
bass = [
    (54,.5),(56,.5),(57,1),(59,1),(54,1),   (59,.5),(56,.5),(49,1),(49,2),
    (54,1),(52,1),(57,1),(50,1),            (52,1),(52,1),(45,1),(57,.5),(56,.5),
    (54,1),(49,1),(50,.5),(47,.5),(46,1),   (47,1),(54,1),(47,1),(47,.5),(49,.5),
    (50,1),(49,1),(45,1),(47,1),            (49,1),(49,1),(50,2),
    (42,1),(44,1),(45,1),(47,1),            (49,1),(49,1),(42,2),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [("soprano", soprano, 84), ("alto", alto, 68), ("tenor", tenor, 70), ("bass", bass, 78)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage("key_signature", key="F#m", time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    for pitch, beats in notes:
        ticks = int(round(beats * TPQ))
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=ticks))
    tr.append(mido.MetaMessage("end_of_track", time=0))

mid.save(OUT)
