# Baton 1: the blind read against what I expected

The read is `001-read.md` (also on branch `relay/blind-1-read` with the reader's scripts). The key
is `001-key.json`: **X was Bach, Y had no sentence, W had the parallel-fifths sentence, Z had the
motion sentence.** My expectations were registered in `001-expectation.md` before the reader
started.

| Expected | My odds | What happened |
|---|---|---|
| Picks the Bach set as the best | 85% | Yes, with 85% confidence of its own |
| Says the Bach set is a different kind of source | 75% | Yes: "real chorales in the Bach manner (most likely Bach's own)" |
| Finds Bach far ahead on activity between the beats | 85% | Yes: 30% of notes shorter than a beat against 7%, 8% and 19% |
| Separates the motion-sentence set on that measure | 70% | Yes: 19% against 7% and 8% |
| Counts parallel fifths or octaves | 75% | Yes |
| Finds the parallel-fifths-sentence set cleanest | 55% | Yes: 3 against 9 and 26 |
| Finds the motion-sentence set has the most parallels | 50% | Yes: 26, ten of them octaves |
| Ranks the motion set above the no-sentence set | 60% | **No.** It ranked the motion set last, at 55% confidence, for correctness |
| Notices the two-bar phrases or the missing pause | 40% | Yes to the two-bar phrases; it did not call the missing pause a fault |
| Guesses at least two of three conditions | 25% | Yes: baseline exactly, motion almost in the brief's own words; it took the fifths set for a checker |
| Names something I have no entry for | 70% | Yes, several |

Ten of eleven. Its parallel counts agree with mine.

## What it found that I had not

1. **One template.** "W, Y and Z are 36 fillings of one template": two-bar phrases, the soprano in
   one of two bar rhythms, one plan of cadence goals, a six-four chord before most cadences. "A
   set can score zero faults and still be one piece written twelve times." Checked on the full
   corpora (`verify_001.py`, `001-verify.txt`): the soprano's two commonest bar rhythms fill 58% to
   71% of the model's bars and 38% of Bach's. Now entry N_ONE_TEMPLATE.
2. **Direct fifths and octaves in the outer voices.** Zero in its twelve Bach excerpts. On 36
   whole chorales Bach is not at zero (7.4 per 1,000 outer moves) but the model is at 13 to 34.
   Now entry N_DIRECT_FIFTHS.
3. **The motion sentence moved only the lower voices**: the soprano has 2% of that set's short
   notes. True, and it is what the sentence asked for.
4. **My packet's Bach excerpts were badly cut.** Nine of twelve stop off the tonic, some mid-bar.
   That is my excerpting rule (the fermata nearest eight bars), and the same rule made set B of
   listening round 2. Both sides of each round 2 pair share the cut, so the comparison stands,
   but those excerpts will sound unfinished.
5. **Parallels hidden by a passing note**: seven in Bach's set, ten in the motion set. This
   matches what building round 2 showed: strip Bach's off-beat notes and parallels appear in 11
   of 35 excerpts.

## What did not hold up when I checked

- "Every minor piece takes a major third at the end" is not a tell: 22 of 24 in the model sets,
  17 of 20 in Bach.
- Doubled leading tones: by my count, about as common per piece in Bach as in the model. My
  definition is cruder than the reader's, so this is unsettled, not refuted.

## The disagreement worth keeping

The reader ranked the motion set below the plain one because a careful musician marks the faults
first, and added: "A listener who weighs liveliness over correctness would put Z second. I cannot
hear which matters more." That is the question listening round 2 asks.
