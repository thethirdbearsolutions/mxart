# Repair that keeps the motion: prediction, written before any repair agent was started

**Why.** Asking for motion in the brief raised motion and made parallels worse: 13 of the 16
motion-sentence chorales have a mid-phrase parallel, 26 in all. In round 1, repairs that
silenced the warning by deleting a passing note lost the listener twice. So the check's job, if
it has one, is to remove the parallels without flattening the piece.

**Method.** The 13 chorales, two arms, one fresh agent per chorale per arm. Both arms get the
piece as text, mxart and its lint, and are told to fix every parallel the lint reports (except
those after a held note), to change as few notes as possible, and to leave the soprano alone.

- **P, plain:** exactly round 1's instruction.
- **K, keep the motion:** the same, plus: "Do not remove or lengthen notes to do it. The piece
  must have as many notes between the beats afterwards as before: if a passing note causes the
  parallel, change its pitch or change the other voice."

**Measures.** Mid-phrase parallels left (mxart and music21's independent test); lower-voice
attacks off the beat before and after; note events changed; soprano notes changed.

**Predictions.**
1. Both arms remove nearly all parallels: 3 or fewer left of 26 in each. My odds: 80%.
2. Arm P loses motion: off-beat attacks fall in at least 4 of 13 chorales. My odds: 65%.
3. Arm K keeps it: off-beat attacks fall in at most 1 of 13. My odds: 75%.
4. Arm K changes more note events per chorale than arm P. My odds: 55%.
5. Arm K introduces more contrary-motion fifths or octaves (music21 minus mxart) than arm P,
   because moving a pitch is riskier than deleting a note. My odds: 50%.

**What it would mean.** If 1 and 3 hold, "motion sentence, then lint, then a repair told to keep
the motion" is a working route to both properties, and the wording of the repair instruction is
part of the knowledge-base entry. If K fails to keep motion or fails to clear parallels, the two
properties are hard to hold together even with a check.

## Result, 2026-12-05 (appended after scoring; nothing above was changed)

Raw output is in `results.txt`; the pieces before and after are in `orig/`, `K/` and `P/`.

| | Mid-phrase parallels | music21's count | Off-beat attacks | Pieces that lost motion | Note events changed per piece | Soprano changed |
|---|---|---|---|---|---|---|
| Before | 26 | 27 | 193 | | | |
| K, keep the motion | 0 | 4 | 193 | 0 of 13 | 3.8 | 0 |
| P, plain | 0 | 3 | 193 | 0 of 13 | 3.8 | 0 |

1. Both arms remove nearly all parallels: **held** (none left in either).
2. Arm P loses motion in at least 4 of 13: **missed**. It lost none. No plain-arm agent deleted a note.
3. Arm K keeps motion: **held**.
4. Arm K changes more notes: **missed** (the same, 3.8).
5. Arm K introduces more contrary-motion faults: **not shown** (4 left by music21's count against 3).

Reading: the two arms are indistinguishable. The keep-the-motion clause was not needed here: in
this sample the plain repair changed pitches and never deleted a note, unlike round 1 where three
of ten repairs deleted a passing note. I cannot say why. The pieces differ (these have four times
the off-beat notes), the tool's README has changed since, and three in ten against none in
thirteen is within what chance allows. What does hold: the route "ask for motion, lint, repair"
ends with motion intact (14% of lower-voice attacks off the beat) and no mid-phrase parallels,
at about 25 seconds per repair. music21 still counts three or four parallels by contrary motion
that mxart's check does not see.
