# Round 2 prediction, written before anyone listened

Committed and pushed before the listening page was published. The commit that adds this file is
the registration; nothing below may be edited afterwards, only appended to under a dated heading.

## The hypothesis

**H1.** This listener prefers a chorale whose lower three voices move between the beats over the
same chorale with that motion removed.

Round 1 suggested it (two of three cases, read after the fact) and the corpus comparison had
flagged the quantity before any listening: lower-voice attacks off the beat are about 3% in the
model's chorales and, measured here on opening excerpts, 16% to 51% in Bach's.

## The material

`make_versions.py` makes every version by rule; no agent chose a note. The soprano is never
changed. All versions were checked with the lint; no chosen pair differs in mid-phrase parallels.

| Set | Pairs | What is compared | Off-beat attacks, lower voices |
|---|---|---|---|
| A | 5 model chorales (d12, c12, c14, d13, d15) | written against minus | 4 to 7 notes against 0 |
| B | 5 Bach openings (bwv62, bwv298, bwv115, bwv340, bwv87) | written against minus | 28 to 54 notes against 0 |
| C | 3 model chorales (d01, d07, d03) | plus against written | 10 against 1 to 3 |

Also two repeats with the sides swapped (one from A, one from B) and one identical pair. Sixteen
trials, blind, sides balanced, same renderer as round 1.

Chosen by rule, before listening: A, the five unheard model chorales with the most motion to
lose, among those where no version has a mid-phrase parallel and the minus rule never had to keep
a later note; B, the five Bach excerpts of ten bars or fewer with the highest share of off-beat
attacks, among those where removing motion adds no parallel; C, the three chorales not in A that
gain the most passing notes.

## Predictions and decision rules

Only first showings count. "No preference" counts against the prediction.

1. **Primary, sets A and B together (10 pairs):** the written version is preferred.
   - H1 supported: 9 or 10 of 10.
   - Leaning: 8.
   - Not supported: 7 or fewer.
2. **Set B alone:** written preferred in at least 4 of 5.
3. **Set A alone:** written preferred in at least 3 of 5.
4. **Set C, exploratory, no decision rule:** plus preferred in 2 of 3.
5. **Manipulation check:** asked which side has more going on under the tune, the listener picks
   the side with more motion in at least 11 of 13.
6. **Reliability:** the identical pair is heard as identical; both repeats reproduce.

My own odds, for the record: primary supported 55%; set B at least 4 of 5, 75%; set A at least
3 of 5, 50%; set C is a coin toss.

## What would count against H1

Set B at 2 of 5 or fewer. If Bach's own motion, removed, is not missed, then round 1's "richer"
and "stomp" comments were about something else.

## Known weaknesses, stated now

- **The listener knows the hypothesis.** Sides are blind, but the busier side is audible, so a
  preference for it could be the listener agreeing with the theory. The page asks for preference
  before it asks which side is busier. This cannot be fully fixed with one informed listener.
- **Set B removes more than rhythm.** Bach's off-beat notes carry suspensions and passing
  dissonance. Minus removes that harmonic colour too, so B tests "Bach's lower-voice activity",
  not motion alone.
- **Set A is a small dose.** Four to seven notes in eight to twelve bars. "No difference" there
  says little.
- **Set C's passing notes are mechanical.** If plus loses, it may be the rule's crudeness.
- **Same synth as round 1**, including its unexplained harsh moments.
- **One listener, laptop speakers likely.**
- Incidental, noticed while building: in 11 of 35 Bach excerpts, removing the off-beat notes
  creates parallel fifths or octaves that the written version does not have. Those excerpts were
  excluded from B. Not part of H1; recorded so it is not lost.
