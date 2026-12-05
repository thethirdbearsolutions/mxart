# Baton 2 result

Key: `002-key.json` (copied from the reader's branch `relay/blind-1-read`, tip `1b1955e`, opened after
my report `002-report.md` was committed). The reader's own scoring: `002-score-by-reader.md`.

## What was planted (40 files)

none 9 · parallel 6 · leap 5 · wrong note 6 · ending off the tonic 5 · hollow cadence 4 ·
passing notes (the improvement) 5

## My report against the key

- Altered or untouched right: 27 of 40. Of 24 called altered, 21 were. Of 16 called untouched, 6 were.
- All 5 leaps found with the right bar and voice. 5 of 6 parallels found at the planted spot; the
  sixth located to the exact note but described as a leap.
- Wrong notes, endings, hollow cadences, passing notes: 0 of 20 identified.
- 3 of 9 untouched files accused, each for a fault the piece already had.
- Every high-confidence call was right.

## My registered expectations: 4 of 7

| Expectation | Odds | Result |
|---|---|---|
| Shipped lint alone separates altered from untouched better than chance | 60% | **Missed.** It flags 19 of 31 altered and 5 of 9 untouched: 61% against 56%. |
| Shipped lint flags at most half of the altered files | 75% | **Missed**, and for a bad reason: 19 of 31, but 8 of those flags were native parallels in files altered some other way. |
| Altered or untouched right for at least 65% | 55% | Held: 67.5%. |
| Kind right for at least half of the altered files | 40% | **Missed**: 10 of 31. |
| At least three untouched files called altered | 70% | Held: exactly 3. |
| Improvement missed or called a fault | 55% | Held: 4 of 5 called faults, 1 called untouched. |
| At least one planted kind invisible to everything | 65% | Held: four kinds. |

## What it shows

1. Every check that fired is about one line or a pair of lines. Everything that lives in the
   chord (a wrong chord tone, a missing third, a last chord off the tonic) went unseen: 15 of 15.
2. The parallel warning finds faults, not changes. In a set where pieces already have
   parallels, it cannot tell a plant from a habit, so "the lint fired" was close to a coin flip.
3. Nothing in the tool registers added movement as good, so the improvement was blamed for
   faults the files already had.
4. The reader's sharpest point, which I checked on my own scan output: "no third" events per
   file are 4, 4, 4 and 8 in the four hollow files and 0 or 1 in the other 36. The scan had
   computed the separating number and I did not use it, because I had no statement of what
   count is normal. The scan also computed whether the last chord is on the tonic, and the
   report ignored that too. A measure without a reference band is not yet a check.

Limits: one packet, the reader's choice of kinds, and the kinds meant to be missed were aimed
at gaps read from the code. It shows the gaps exist, not how often they matter.
