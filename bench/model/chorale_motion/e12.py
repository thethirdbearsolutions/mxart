import mido

TPQ = 480
S16 = TPQ // 4  # durations below are in sixteenths

soprano = [
    (67, 4), (72, 4), (74, 4), (75, 4),
    (77, 4), (75, 4), (74, 8),
    (70, 4), (75, 4), (74, 4), (75, 2), (74, 2),
    (72, 4), (70, 2), (68, 2), (67, 8),
    (70, 4), (68, 2), (70, 2), (72, 4), (73, 4),
    (72, 4), (71, 4), (72, 8),
    (75, 4), (77, 4), (79, 4), (77, 4),
    (75, 4), (74, 4), (72, 4), (71, 4),
    (72, 16),
]
alto = [
    (63, 2), (65, 2), (67, 4), (65, 4), (67, 4),
    (68, 4), (67, 8), (67, 2), (65, 2),
    (63, 4), (63, 4), (65, 4), (63, 4),
    (65, 4), (65, 8), (63, 4),
    (67, 4), (65, 8), (68, 4),
    (67, 4), (65, 4), (63, 4), (63, 2), (65, 2),
    (67, 4), (68, 4), (67, 4), (70, 4),
    (67, 4), (68, 4), (67, 4), (65, 12),
    (64, 8),
]
tenor = [
    (60, 8), (59, 4), (60, 4),
    (60, 2), (58, 2), (60, 8), (59, 4),
    (58, 4), (60, 4), (58, 2), (60, 2), (58, 4),
    (60, 4), (62, 4), (58, 8),
    (60, 4), (60, 2), (61, 2), (60, 4), (56, 2), (58, 2),
    (63, 4), (62, 4), (60, 8),
    (60, 4), (58, 4), (58, 2), (60, 2), (62, 4),
    (63, 2), (62, 2), (60, 4), (63, 4), (62, 4),
    (60, 4), (58, 2), (56, 2), (55, 8),
]
bass = [
    (48, 2), (50, 2), (51, 4), (50, 4), (48, 4),
    (50, 4), (51, 2), (53, 2), (55, 4), (43, 4),
    (55, 4), (56, 8), (55, 4),
    (56, 4), (58, 2), (46, 2), (51, 8),
    (52, 4), (53, 2), (55, 2), (56, 4), (53, 4),
    (55, 4), (55, 4), (56, 4), (55, 2), (53, 2),
    (51, 4), (50, 4), (51, 4), (46, 4),
    (48, 4), (53, 4), (55, 4), (43, 4),
    (48, 16),
]

BAR = 4 * TPQ
# (tick, bpm): gentle breathing at cadences, broadening at the close
tempi = [(0, 66), (7 * BAR + 2 * TPQ, 58), (8 * BAR, 50), (8 * BAR + 2 * TPQ, 44)]

mid = mido.MidiFile(type=1, ticks_per_beat=TPQ)
voices = [("soprano", soprano, 86), ("alto", alto, 70), ("tenor", tenor, 72), ("bass", bass, 78)]

for ch, (name, notes, vel) in enumerate(voices):
    events = []  # (tick, order, message)
    if ch == 0:
        events.append((0, 0, mido.MetaMessage("time_signature", numerator=4, denominator=4)))
        events.append((0, 0, mido.MetaMessage("key_signature", key="Cm")))
        for tick, bpm in tempi:
            events.append((tick, 0, mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm))))
    events.append((0, 0, mido.Message("program_change", channel=ch, program=19)))
    t = 0
    for pitch, dur in notes:
        d = dur * S16
        events.append((t, 2, mido.Message("note_on", channel=ch, note=pitch, velocity=vel)))
        events.append((t + d, 1, mido.Message("note_off", channel=ch, note=pitch, velocity=0)))
        t += d
    events.sort(key=lambda e: (e[0], e[1]))
    track = mido.MidiTrack()
    track.append(mido.MetaMessage("track_name", name=name, time=0))
    now = 0
    for tick, _, msg in events:
        track.append(msg.copy(time=tick - now))
        now = tick
    track.append(mido.MetaMessage("end_of_track", time=0))
    mid.tracks.append(track)

mid.save("/home/user/mxbench/model/chorale_motion/e12.mid")
