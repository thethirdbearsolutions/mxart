# The motion sentence: prediction, written before the chorales exist

Committed before any of the sixteen agents was started.

**Question.** One sentence in the brief brought parallel fifths down to Bach's rate. Does one
sentence do the same for the gap in lower-voice motion?

**Method.** Sixteen fresh agents, one chorale each, the same brief, keys and metres as c01 to c16
(no sentence) and d01 to d16 (parallel-fifths sentence), with this sentence added and no other:

> Let the lower voices move between the beats with passing notes and suspensions, as Bach's do.

Files e01 to e16. No listening is involved.

**Measures.** Share of alto, tenor and bass attacks that fall off the beat (the measure used in
listening round 2); mid-phrase parallel fifths and octaves per 1,000 paired moves; voices tripping
W_MONOTONE; bars with a rhythm not heard before.

**Reference points.** Lower-voice off-beat share, median per piece: about 4% in c01 to c16 and
d01 to d16; 16% to 51% across 35 Bach openings, median about 24%. Parallel fifths: 7.2 per 1,000
without a sentence, 0.6 with the parallel-fifths sentence, 0.7 in Bach.

**Predictions.**
1. The median off-beat share rises to at least 15%. My odds: 70%.
2. It does not reach Bach's median of 24%. My odds: 65%.
3. Parallel fifths get worse than the no-sentence rate of 7.2 per 1,000, because more motion
   means more chances and this brief says nothing about them. My odds: 50%.
4. Fewer voices trip W_MONOTONE than the 8 in 26 seen without the sentence. My odds: 70%.

**What would be interesting either way.** If the share barely moves, motion is unlike parallel
fifths: knowing the rule is not enough, and a check or an edit step has a job. If it moves but
parallels rise, the two sentences have to be tested together.

## Result, 2026-12-05 (appended after scoring; nothing above was changed)

Raw output is in `results.txt`; the sixteen chorales and their scripts are in `bench/model/chorale_motion/`.

| | Lower-voice attacks off the beat, median (range) | Parallel 5ths / 8ves per 1,000 moves | Voices on one pitch | Bars with a new rhythm |
|---|---|---|---|---|
| No sentence (15) | 5.6% (0 to 10) | 6.3 / 0.0 | 5 | 38% |
| Parallel-fifths sentence (16) | 3.4% (1 to 8) | 0.6 / 0.6 | 3 | 38% |
| Motion sentence (16) | 14.1% (9 to 20) | 8.2 / 4.4 | 1 | 62% |
| Bach, 36 chorales | 24.8% (3 to 51) | 0.7 / 0.1 | 0 | 72% |

1. Median at least 15%: **missed, narrowly** (14.1%). Seven of sixteen pieces reach 15%.
2. Does not reach Bach's median: **held**. No piece reaches 24.8%; the highest is 20%.
3. Parallel fifths worse than with no sentence: **held** (8.2 against 6.3 on the same scorer), and
   parallel octaves went from none to 4.4. Thirteen of sixteen pieces have a mid-phrase parallel.
4. Fewer voices parked on one pitch: **held** (1 in 16 pieces against 5 in 15).

Reading: the sentence moves every piece (the lowest motion chorale is as busy as the busiest
unprompted one) but gets a little over half way to Bach, and the extra motion comes with more
parallels. Motion is not like parallel fifths: one sentence does not close it, and it trades
against the other fault. Composing took longer too (median about 5 minutes against about 4).

Not tested: both sentences together.
