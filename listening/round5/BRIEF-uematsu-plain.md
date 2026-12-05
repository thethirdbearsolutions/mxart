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
