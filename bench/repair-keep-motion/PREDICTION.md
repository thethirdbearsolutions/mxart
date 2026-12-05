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
