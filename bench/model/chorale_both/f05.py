import mido

TPQ = 480
OUT = "/home/user/mxbench/model/chorale_both/f05.mid"

# (midi pitch, length in quarter notes); 8 bars of 4/4 in D major
soprano = [
    (69, 1), (71, 1), (69, .5), (67, .5), (66, 1),
    (67, 1), (66, 1), (64, 2),
    (66, 1), (69, 1), (71, 1), (73, 1),
    (74, 1), (71, 1), (69, 2),
    (69, 1), (74, 1), (73, 1), (71, 1),
    (76, 1), (73, 1), (71, 2),
    (74, 1), (76, 1), (78, 1), (74, 1),
    (76, .5), (74, .5), (73, 1), (74, 2),
]
alto = [
    (66, 2), (64, 1), (62, 1),
    (59, 1), (62, 2), (61, 1),
    (62, 1), (64, 1), (68, 1), (69, 1),
    (69, 1), (68, 1), (64, 2),
    (66, 1), (67, 1), (69, 1), (66, 1),
    (64, 2), (62, 2),
    (69, 1), (67, 1), (66, 2),
    (67, 1), (67, 2), (66, 1),
]
tenor = [
    (62, 2), (57, 2),
    (55, 1), (57, 1), (57, 2),
    (57, 1), (57, .5), (61, .5), (62, 1), (64, 1),
    (66, 1), (64, .5), (62, .5), (61, 2),
    (62, 1), (62, 1), (64, 1), (62, .5), (61, .5),
    (59, 1), (58, 1), (54, 2),
    (62, 1), (61, 1), (62, 1), (62, .5), (61, .5),
    (59, 1), (64, 1), (62, 2),
]
bass = [
    (50, .5), (49, .5), (47, 1), (49, 1), (50, 1),
    (52, 1), (54, .5), (55, .5), (57, 1), (45, 1),
    (50, 1), (49, 1), (47, 1), (45, 1),
    (50, 1), (52, 1), (45, 2),
    (50, .5), (49, .5), (47, 1), (45, 1), (47, 1),
    (43, 1), (42, 1), (47, 2),
    (54, 1), (52, 1), (50, .5), (49, .5), (47, 1),
    (55, 1), (57, 1), (50, 2),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
for ch, (name, notes, vel) in enumerate([
        ("soprano", soprano, 84), ("alto", alto, 70),
        ("tenor", tenor, 70), ("bass", bass, 78)]):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(66), time=0))
        tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage("key_signature", key="D", time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    for pitch, beats in notes:
        ticks = int(round(beats * TPQ))
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=ticks))
    tr.append(mido.MetaMessage("end_of_track", time=0))
mid.save(OUT)
