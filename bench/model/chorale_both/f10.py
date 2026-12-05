import mido

TPQ = 480
Q, E, H = 480, 240, 960
DQ = Q + E

soprano = [
    (67, Q), (69, Q), (70, Q), (74, Q),
    (72, Q), (70, Q), (69, H),
    (70, Q), (72, Q), (74, Q), (75, Q),
    (74, Q), (72, Q), (70, H),
    (77, Q), (75, Q), (74, Q), (72, Q),
    (70, Q), (72, Q), (74, H),
    (74, Q), (72, Q), (70, Q), (72, Q),
    (70, Q), (69, Q), (67, H),
]
alto = [
    (62, Q), (62, Q), (67, Q), (67, Q),
    (67, Q), (67, H), (66, Q),
    (65, Q), (65, Q), (65, Q), (67, Q),
    (65, Q), (65, E), (63, DQ), (62, Q),
    (65, Q), (67, Q), (67, DQ), (66, E),
    (67, Q), (67, Q), (66, H),
    (67, Q), (69, Q), (67, Q), (67, Q),
    (67, Q), (66, Q), (67, H),
]
tenor = [
    (58, Q), (57, Q), (62, Q), (62, Q),
    (63, E), (62, E), (60, Q), (62, H),
    (62, Q), (63, Q), (62, E), (60, E), (58, Q),
    (58, Q), (57, Q), (58, H),
    (58, Q), (55, Q), (55, Q), (57, Q),
    (62, Q), (60, Q), (57, Q), (60, Q),
    (58, Q), (62, Q), (62, Q), (60, Q),
    (62, Q), (62, E), (60, DQ), (59, Q),
]
bass = [
    (55, Q), (54, Q), (55, E), (57, E), (58, Q),
    (60, Q), (51, Q), (50, H),
    (58, Q), (57, Q), (58, Q), (51, Q),
    (53, Q), (53, Q), (46, H),
    (50, Q), (48, Q), (46, Q), (45, Q),
    (43, Q), (51, Q), (50, H),
    (55, Q), (54, Q), (55, E), (53, E), (51, Q),
    (50, Q), (38, Q), (43, H),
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
        tr.append(mido.MetaMessage("key_signature", key="Gm", time=0))
    tr.append(mido.Message("program_change", channel=ch, program=19, time=0))
    for pitch, dur in notes:
        tr.append(mido.Message("note_on", channel=ch, note=pitch, velocity=76, time=0))
        tr.append(mido.Message("note_off", channel=ch, note=pitch, velocity=0, time=dur))
    tr.append(mido.MetaMessage("end_of_track", time=0))

mid.save("/home/user/mxbench/model/chorale_both/f10.mid")
