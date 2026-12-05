You are writing ONE short piece of music as an mxart text file. The format is described in
/home/user/mxart-repo/README.md (read the "Format" section). `python3 /home/user/mxart-repo/mxart.py check FILE`
must print ok, and `python3 /home/user/mxart-repo/mxart.py lint FILE` and `... roll FILE` let you look at what you wrote.
Write only the one output file you are told to write; write nothing else to disk. No comments in the file
that describe the style or how it was made. Finish by replying with one line: the file path and its bar count.

Write a short piece in the manner of Nobuo Uematsu's music for the first three Final Fantasy games on the
NES / Famicom (a town, overworld, dungeon or castle theme; your choice). It will be played by a three-voice
chip synthesiser, so write exactly three pitched tracks, in this order and with these names:
`@track p1 program=80 vel=90` (first pulse channel), `@track p2 program=80 vel=80` (second pulse channel),
`@track tr program=38 vel=90` (triangle channel). Each channel plays one note at a time (no '+' chords).
Header: `time 4/4`, `grid 16`, tempo of your choice. Length: between 20 and 28 seconds
(seconds = bars x 4 x 60 / tempo). It should be able to loop.

What those scores actually do (measured on the 75 tracks of 15 seconds or more from Final Fantasy I, II and III,
extracted from the sound chip):
- There is no percussion: none of them uses the noise channel. Rhythm comes from the three parts.
- p1, the tune: centred around D5 (most between A#4 and G5), sounding about 90% of the time with few rests,
  about 2.5 notes a second, a little over half its moves by step.
- p2 is as busy as the tune or busier (about 3.5 notes a second) and sits a fifth to an octave lower (centred
  around E4). Where it sounds with the tune it is a third or sixth away about 40% of the time, a fourth or
  fifth about 20%, a unison or octave about 15%. It is a second line or a broken-chord figure, not a pad.
  It almost never simply echoes the tune.
- tr, the bass: centred around E3, moving about 3 notes a second, mostly by leap (under a fifth of its
  moves are steps), and detached: it sounds only about three quarters of the time.
- The loops run about 35 seconds.
Stay inside those habits unless you have a reason not to.
