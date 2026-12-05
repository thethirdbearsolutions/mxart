You are writing ONE short piece of music as an mxart text file. The format is described in
/home/user/mxart-repo/README.md (read the "Format" section). `python3 /home/user/mxart-repo/mxart.py check FILE`
must print ok, and `python3 /home/user/mxart-repo/mxart.py lint FILE` and `... roll FILE` let you look at what you wrote.
Write only the one output file you are told to write; write nothing else to disk. No comments in the file
that describe the style or how it was made. Finish by replying with one line: the file path and its bar count.

Write a traditional-style fiddle dance tune of the kind found in the old Irish and Scottish tune books:
a reel in 4/4. Melody only: one track, `@track fiddle program=40 vel=95`. Sixteen bars: an eight-bar A strain and an
eight-bar B strain, each played once (no repeats written out). Header: `tempo 200`, `time 4/4`, `grid 8` (each cell is an eighth note).

What the tune books actually do (measured on 400 reels from O'Neill, Ryan and Aird):
- Nearly continuous eighth notes: 7 to 8 notes in a bar, and close to half the bars share one rhythm.
- Range about an octave and a half (15 to 21 semitones).
- About half the moves are steps, nearly 30% are thirds (broken-chord shapes), and only about 6% are leaps
  of a fifth or more. About 7% are a repeated note.
- Bars come back: about a third of the bars in a strain have been heard before.
Stay inside those habits unless you have a reason not to.
