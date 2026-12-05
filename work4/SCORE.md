# Baton 4: the pairs scored both ways

Key: `work4/key.json` (SHA-256 a08a34ec…3a1d, as announced). Report: `relay/004-report.md` on main,
written before the key. The report keeps two columns: what `revise`'s lines say under fixed rules
(**tool**), and the reader's call after also reading the list of changed notes (**call**).

## Against the key

Same or changed: 46 of 46 in both columns.

Direction, by kind. "Right" means the better file by my label was named.

| Kind | Pairs | My label | Tool: right / wrong / cannot tell | Call: right / wrong / cannot tell |
|---|---|---|---|---|
| parallel | 3 | original | 3 / 0 / 0 | 3 / 0 / 0 |
| leap | 2 | original | 2 / 0 / 0 | 2 / 0 / 0 |
| hollow | 3 | original | 3 / 0 / 0 | 3 / 0 / 0 |
| endbass | 2 | original | 2 / 0 / 0 | 2 / 0 / 0 |
| deceptive | 3 | original | 0 / 0 / 3 | 0 / 0 / 3 |
| wrongnote | 4 | original | 3 / 0 / 1 | 3 / 0 / 1 |
| slip | 3 | original | 1 / 2 / 0 | 3 / 0 / 0 |
| swap | 3 | original | 2 / 0 / 1 | 0 / 3 / 0 (called "neither") |
| passing | 4 | revision | 3 / 0 / 1 | 4 / 0 / 0 |
| repair | 4 | revision | 4 / 0 / 0 | 3 / 0 / 0, one "gains and loses" |
| suspension | 3 | revision | 0 / 0 / 3 | 0 / 0 / 3 |
| **the 34 with a definite better file** | 34 | | **23 / 2 / 9** | **23 / 4 / 7** |
| flatrepair | 3 | trade | the repaired file called better, 3 of 3 | the same, 3 of 3 |
| neutral | 3 | neither | cannot tell, 3 of 3 | cannot tell, 3 of 3 |

## What stands out

1. **With the original beside it, direction was right 23 times in 34 and wrong 2 to 4 times.** In
   packet 3, without the original, the same kinds scored 12 of 33 and no improvement was found.
   Here 7 of 11 improvements were named as improvements by the tool alone.
2. **The tool pointed at the faulty file in two of three displaced bars.** A voice an eighth late
   raises "attacks off the beat" and "note lengths" into Bach's band. The reader overruled it from
   the note list. This is the first case in four packets of a measure rewarding a fault.
3. **A lazy repair and a careful one read the same.** All three flatrepair pairs (the parallel
   removed by repeating the previous note) were called plainly better, with no line about the
   flattened voice. The one pair where the reader did write "gains and loses" (`5217cd`) is one of
   my careful repairs: there the original's "moves by step" was higher. So the step measure moved
   on the careful repair and not on the lazy ones.
4. **Wrong notes were mostly caught, for thin reasons.** Three of four right: two on "no third"
   rising by 3 to 5 points, one on "moves by step" crossing a band edge by 3 points. The reader
   marked all three low confidence, rightly. The fourth moved nothing.
5. **Nothing speaks for a suspension or against a wrong final chord.** Six pairs, six "cannot
   tell". The reader recognised the suspensions from the note list ("reads like a suspension; if
   so b is better") and the last-chord changes ("looks like the last chord"), and declined to
   call either without a line to rest on.
6. **The voice exchange is a fair disagreement with my label.** I labelled the original better
   (crossed voices, broken lines). The reader called all three "neither": the same notes sound,
   and every track has the same timbre. For a listener that is right. For a singer or a score
   reader it is not. I should have labelled these "neither as sound, worse as parts".

## My expectations against what happened

| # | Expectation | Odds | Result |
|---|---|---|---|
| 1 | Identical pairs called same, all others changed | 90% | Yes, 46 of 46 |
| 2 | Right on at least 9 of 10 parallel, leap, hollow, endbass | 80% | Yes, 10 |
| 3 | Right on at most 1 of 3 deceptive | 55% | Yes, 0 (all "cannot tell") |
| 4 | Right on at most 2 of 4 wrongnote | 60% | **No**, 3 |
| 5 | At least 2 of 3 slip pairs called improved | 50% | **No** by the reader's call (0); yes by the tool column (2) |
| 6 | At least 3 of 4 passing called improved | 65% | Yes, 4 |
| 7 | At least 3 of 4 repair called improved | 75% | Yes, 3, and one "gains and loses" |
| 8 | At most 1 of 3 suspension called improved | 55% | Yes, 0 |
| 9 | At least 2 of 3 flatrepair called plainly improved | 65% | Yes, 3 |
| 10 | Right on at most 1 of 3 swap | 50% | Yes, 0 |
| 11 | At most 1 of 3 neutral called "neither" | 60% | Yes, 0 (all "cannot tell") |
| 12 | Right on 20 to 27 of the 34 definite pairs | 60% | Yes, 23 |
| 13 | Wrong directions outnumber "cannot tell" | 50% | **No**: 4 against 7 (tool: 2 against 9) |

Ten of thirteen. I underrated two things: how often a wrong note nudges one of the chord or line
measures, and the reader's willingness to say "cannot tell" and to overrule a line that pointed
the wrong way.

## What this says

1. The two-file mode did what it was built for. Changes cannot hide, most directions are right,
   and improvements are visible for the first time.
2. Its failures are of two kinds. Silent: wrong final chord, suspension, a neutral change (9
   pairs). Misleading: a displaced bar reads as "closer to Bach" (2 pairs), and a lazy repair
   reads as a clean win (3 pairs).
3. "Toward the reference" is not "better". A measure taken as a median over a piece rewards any
   change that moves the number, including damage.
4. Limits: 46 pairs, two to four per kind, one reader, labels by me, and one of my labels (swap)
   did not survive the reader's argument.
