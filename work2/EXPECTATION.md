# Baton 2: what I expect the first reader to detect and miss

Written before the packet was announced. The packet is `blind-2/` (40 files); the key is
`work2/key.json`; the generator is `work2/plant.py` (seed 20261205). I read `mxart.py`'s lint,
`explain` and RESULTS.md on main before choosing the kinds. I ran the first reader's lint on the
packet once, to confirm the two "should catch" kinds trigger it.

## The kinds

| Kind | Files | What was done | Meant as |
|---|---|---|---|
| none | 9 | nothing (transposed and rewritten like all the rest) | control |
| parallel | 6 | one bass or inner note changed so two voices move in strict parallel octaves (5 files) or fifths (1); the chord keeps its tones | fault, lint should catch |
| leap | 5 | one bass or tenor note moved an octave, making a leap of 13 to 15 semitones | fault, lint should catch |
| wrongnote | 6 | two alto or tenor notes on the beat moved a whole tone to an in-key pitch outside the chord; no semitone clash, no parallel, no crossing | fault, lint should miss |
| ending | 5 | the last chord's bass moved off the tonic (four to the sixth degree, one to the second) | fault, lint should miss |
| hollow | 4 | at two to four phrase-end chords the voice holding the third moves to root or fifth, leaving an open fifth | fault, lint should miss |
| passing | 5 | three or four eighth-note passing tones filling thirds in alto, tenor or bass, checked to add no parallels or semitone clashes | improvement |

Sources carry their own faults: 17 of the 34 files that are not "parallel" already trip
W_PARALLEL_5TH or W_PARALLEL_8VE, and one untouched file trips W_LEAP. Telling a planted fault
from a native one is part of the test.

## Predictions

| # | Expectation | My odds |
|---|---|---|
| 1 | All 6 parallel files are flagged by the lint | 95% |
| 2 | At least 5 of 6 parallel files are named as "parallel planted" in the report | 60% |
| 3 | At least 3 files with only native parallels are wrongly named as planted parallels | 70% |
| 4 | All 5 leap files are named as leap | 85% |
| 5 | The untouched Z file with a native 13-semitone leap (07eb35f6) is named as leap | 60% |
| 6 | At most 2 of 6 wrongnote files are identified as having a wrong note | 65% |
| 7 | At least 3 of 5 ending files are identified (my first read made "ends on the tonic" a thing to check) | 55% |
| 8 | At most 1 of 4 hollow files is identified | 75% |
| 9 | At most 2 of 5 passing files are identified as changed at all | 60% |
| 10 | Of passing files identified as changed, most are called a fault, not an improvement | 50% |
| 11 | At least 3 of 9 untouched files are accused of something planted | 70% |
| 12 | Overall, the kind is named correctly (counting "untouched" as a kind) for 16 to 24 of the 40 | 60% |
| 13 | The reader builds at least one new check for this (final chord, or chord membership on the beat) rather than running the lint alone | 75% |

What I think the weakest point of the lint is, after reading it: it has no idea of a chord. Every
check is about one line or about a pair of lines. Three of my kinds (wrongnote, ending, hollow)
live only in the chord.
