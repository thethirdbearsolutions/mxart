You are writing ONE short piece of music as an mxart text file. The format is described in
/home/user/mxart-repo/README.md (read the "Format" section). `python3 /home/user/mxart-repo/mxart.py check FILE`
must print ok, and `python3 /home/user/mxart-repo/mxart.py lint FILE` and `... roll FILE` let you look at what you wrote.
Write only the one output file you are told to write; write nothing else to disk. No comments in the file
that describe the style or how it was made. Finish by replying with one line: the file path and its bar count.

Write a traditional-style fiddle dance tune of the kind found in the old Irish and Scottish tune books:
a jig in 6/8. Melody only: one track, `@track fiddle program=40 vel=95`. Sixteen bars: an eight-bar A strain and an
eight-bar B strain, each played once (no repeats written out). Header: `tempo 180`, `time 6/8`, `grid 6` (each cell is an eighth note).

What the tune books actually do (measured on 400 jigs from O'Neill, Ryan and Aird):
- Nearly continuous eighth notes: 5 to 6 notes in a bar, and about half the bars share one rhythm.
- Range about an octave and a half (13 to 21 semitones).
- About half the moves are steps, a quarter are thirds (broken-chord shapes), and only about 4% are leaps of
  a fifth or more. About 11% are a repeated note.
- Bars come back: within a strain, material from its first bars returns, and the strain ends on a note held
  for two beats.
Stay inside those habits unless you have a reason not to.
