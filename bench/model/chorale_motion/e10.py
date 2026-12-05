import mido

TPQ = 480
OUT = "/home/user/mxbench/model/chorale_motion/e10.mid"

# (midi pitch, length in quarter notes); G minor, 4/4, 8 bars
soprano = [
    (67,1),(69,1),(70,1),(74,1),
    (72,1),(70,1),(69,2),
    (70,1),(72,1),(74,1),(75,1),
    (74,1),(72,1),(70,2),
    (74,1),(75,1),(74,1),(72,1),
    (70,1),(69,1),(67,2),
    (75,1),(74,1),(72,1),(70,1),
    (69,1),(66,1),(67,2),
]
alto = [
    (62,2),(62,.5),(63,.5),(65,1),
    (63,.5),(65,.5),(67,1.5),(66,1.5),
    (67,1),(65,1),(65,1),(67,1),
    (65,1),(63,1),(62,2),
    (67,2.5),(65,.5),(63,1),
    (62,1),(62,.5),(60,.5),(58,1),(63,1),
    (67,1.5),(65,.5),(63,1),(62,1),
    (63,1),(62,1),(62,2),
]
tenor = [
    (58,1),(57,1),(58,1),(59,1),
    (60,1),(62,1),(62,2),
    (62,1),(63,1),(62,.5),(60,.5),(58,1),
    (58,1.5),(57,.5),(58,2),
    (58,1),(60,1),(62,1),(57,1),
    (55,1),(54,1),(55,1),(58,1),
    (60,1),(58,1),(57,1),(58,1),
    (60,1),(60,2),(59,1),
]
bass = [
    (55,1),(54,1),(55,1),(55,1),
    (48,1),(43,.5),(46,.5),(50,2),
    (55,1),(57,1),(58,1),(51,1),
    (53,1),(41,1),(46,2),
    (55,1),(48,1),(46,1),(48,1),
    (50,1),(50,1),(51,1.5),(50,.5),
    (48,1),(55,1),(54,1),(55,.5),(51,.5),
    (48,1),(50,1),(43,2),
]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [("soprano", soprano, 84), ("alto", alto, 70), ("tenor", tenor, 72), ("bass", bass, 76)]
for ch, (name, notes, vel) in enumerate(voices):
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if ch == 0:
        tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        tr.append(mido.MetaMessage("key_signature", key="Gm", time=0))
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(66), time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    for pitch, beats in notes:
        ticks = int(round(beats * TPQ))
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=vel, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=ticks))
    tr.append(mido.MetaMessage("end_of_track", time=0))
mid.save(OUT)
