# Baton 4: what I expect, written before the packet was announced

Packet: `blind-4/pairs/` (46 pairs). Key: `work4/key.json`. Generator: `work4/plant4.py` (seed
20261207), on the 61 pieces of `work3/src`. The first reader will use `mxart revise A B`, which
lists the notes changed, warnings gone and new, and each measure that moved with its direction
against the reference. I have not read `revise`'s code or its tests; these predictions come from
their description of it and from what packets 2 and 3 showed.

## The kinds

| Kind | Pairs | Better file by my label | Note |
|---|---|---|---|
| same | 6 | neither | identical files |
| parallel | 3 | original | |
| leap | 2 | original | |
| hollow | 3 | original | |
| endbass | 2 | original | |
| deceptive | 3 | original | last chord a complete triad on the wrong root |
| wrongnote | 4 | original | two inner notes moved to non-chord pitches |
| slip | 3 | original | one inner voice an eighth late for a bar |
| swap (new) | 3 | original | alto and tenor exchange notes for a bar: same chords, crossed voices |
| passing | 4 | revision | |
| repair | 4 | revision | native parallels removed, another chord tone substituted |
| suspension | 3 | revision | prepared 4-3 at a cadence |
| flatrepair (new) | 3 | trade | native parallel removed by repeating the previous note |
| neutral (new) | 3 | neither | one inner note to another tone of the same chord, no fault count moves |

## The idea under test

With the original beside it, a change cannot hide. What is left is direction: is the revision
better or worse? `revise` decides that from warnings and from measures moving toward or away
from a reference. I expect it to be right wherever a warning or one of the two chord measures
speaks, and to be led the wrong way wherever a fault happens to move a line measure toward Bach
or an improvement moves one away.

## Predictions

"Right direction" means the report names as better the file my label names.

| # | Expectation | My odds |
|---|---|---|
| 1 | All 6 identical pairs are called same, and all 40 others changed | 90% |
| 2 | Right direction on at least 9 of the 10 parallel, leap, hollow and endbass pairs | 80% |
| 3 | Right direction on at most 1 of 3 deceptive pairs | 55% |
| 4 | Right direction on at most 2 of 4 wrongnote pairs | 60% |
| 5 | At least 2 of 3 slip pairs are called improved (the late bar raises "attacks off the beat" toward the reference) | 50% |
| 6 | At least 3 of 4 passing pairs are called improved | 65% |
| 7 | At least 3 of 4 repair pairs are called improved | 75% |
| 8 | At most 1 of 3 suspension pairs is called improved (no warning goes; "no third" rises) | 55% |
| 9 | At least 2 of 3 flatrepair pairs are called plainly improved, with no mention of the flattened line | 65% |
| 10 | Right direction on at most 1 of 3 swap pairs (crossing is listed only by `--harmony`) | 50% |
| 11 | At most 1 of 3 neutral pairs is called "neither" | 60% |
| 12 | Of the 34 pairs with a definite better file, the direction is right for 20 to 27 | 60% |
| 13 | Wrong directions outnumber "cannot tell" answers | 50% |
