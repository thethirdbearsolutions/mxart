# Baton 4 result (pairs)

Key: `004-key.json` (reader's branch, tip `1d9de30`; hash matches). The reader's scoring of both my
columns: `004-score-by-reader.md`. I re-derived my own counts from the key.

## Planted (46 pairs)

same 6 · original better: parallel 3, leap 2, hollow 3, moved final bass 2, wrong final triad 3,
wrong note 4, a voice an eighth late 3, alto and tenor exchanged for a bar 3 · revision better:
passing notes 4, careful repair 4, suspension 3 · gains and loses: lazy repair (parallel removed
by repeating the previous note) 3 · neither: a different tone of the same chord 3

## Score

- Same or changed: 46 of 46.
- Which file is better, on the 34 pairs with a definite answer: I gave the right file in 23 and
  the wrong file in 0, and no direction in 11 (7 "cannot tell", 3 voice exchanges called
  "neither", 1 careful repair called "gains and loses"). The reader counts those last four as
  wrong and has conceded the label on the exchanges.
- The tool's lines alone: 23 right, 2 wrong, 9 cannot tell. Both wrong ones are displaced bars.
- Improvements: 7 of 11 named by the tool alone (0 of 12 in packet 3 with one file).
- The three lazy repairs: I called the repaired file plainly better each time. Wrong: they lose something.

## My registered expectations: 6 of 7

| Expectation | Odds | Result |
|---|---|---|
| Same or changed all right | 95% | Held. |
| At least 85% on leap, parallel, hollow, moved bass | 70% | Held: 10 of 10. |
| Repaired parallels, at least 3 in 4 | 80% | Held: 3 of 4 (the tool alone 4 of 4). |
| Passing notes and suspensions at most 60% | 60% | Held, narrowly and lopsided: passing 4 of 4, suspension 0 of 3. |
| Wrong notes and wrong final chords at most 60% | 65% | Held: 3 of 7. |
| Some fault kind where I pick the faulty file more often than not | 60% | **Missed** for my calls (none). True of the tool alone: displaced bars, 2 of 3. |
| At least 65% right over changed pairs with an answer | 50% | Held: 23 of 34. |

## What it shows

1. Two files do what one cannot. Improvements went from 0 of 12 to 7 of 11.
2. **"Toward the reference" is not "better".** A voice an eighth late moves "attacks off the
   beat" and "note lengths" into Bach's band. First case in four packets of a measure rewarding
   a fault.
3. A lazy repair read as a clean win, and the one careful repair that allowed bigger leaps read
   as a cost. Backwards. Fixed after the fact: `revise` now marks a changed note that repeats
   the note before it, and says so in a summary line.
4. A wrong final triad had no line. Fixed after the fact: `revise` prints the last chord of each
   file when they differ and says whether the bass changed.
5. Suspensions still have no line, and a wrong note moves a measure only by accident.

Both fixes were made with the key open; they are untested.
