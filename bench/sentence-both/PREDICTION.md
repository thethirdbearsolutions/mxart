# Both sentences together: prediction, written before the chorales exist

Committed before any of the sixteen agents was started.

**Question.** The parallel-fifths sentence removed parallels and left motion flat. The motion
sentence raised motion and made parallels worse. Can the model hold both at once when asked for
both?

**Method.** Sixteen fresh agents, one chorale each, same brief, keys and metres as the c, d and e
series, with both sentences added and nothing else:

> Avoid parallel fifths and parallel octaves between voices. Let the lower voices move between
> the beats with passing notes and suspensions, as Bach's do.

Files f01 to f16. Scored by `bench/sentence-motion/score.py`.

**Reference points** (same scorer): off-beat share of lower-voice attacks 5.6% with no sentence,
3.4% with the parallel-fifths sentence, 14.1% with the motion sentence, 24.8% in Bach. Parallel
fifths per 1,000 moves: 6.3, 0.6, 8.2, 0.7.

**Predictions.**
1. Motion lands below the motion sentence alone: median under 14.1%. My odds: 60%.
2. Motion stays well above no sentence: median at least 9%. My odds: 80%.
3. Parallel fifths land between the two single-sentence results, at 3 per 1,000 or fewer.
   My odds: 60%.
4. Both targets at once, median motion at least 15% and parallel fifths at 1.5 per 1,000 or
   fewer: my odds 15%.

**What each outcome would mean.** If 4 holds, two sentences are enough and the check's only job
is confirmation. If motion holds and parallels do not, the check has a real job. If parallels
hold and motion collapses, the model is trading one for the other and neither sentence is free.

## Result, 2026-12-05 (appended after scoring; nothing above was changed)

Raw output is in `results.txt`; the chorales are in `bench/model/chorale_both/`.

| | Lower-voice attacks off the beat, median | Parallel 5ths / 8ves per 1,000 moves | Voices on one pitch | Bars with a new rhythm |
|---|---|---|---|---|
| No sentence | 5.6% | 6.3 / 0.0 | 5 | 38% |
| Parallel-fifths sentence | 3.4% | 0.6 / 0.6 | 3 | 38% |
| Motion sentence | 14.1% | 8.2 / 4.4 | 1 | 62% |
| **Both sentences** | **12.2%** | **2.6 / 0.5** | **0** | **56%** |
| Motion sentence, then lint and repair | 14.1% | 0 / 0 | | |
| Bach | 24.8% | 0.7 / 0.1 | 0 | 72% |

1. Motion below the motion sentence alone: **held** (12.2% against 14.1%).
2. Motion at least 9%: **held**.
3. Parallel fifths at 3 per 1,000 or fewer: **held** (2.6).
4. Both targets at once (15% and 1.5): **did not happen**, as expected.

Reading: asked for both, the model gives most of each and all of neither. Parallels are four
times Bach's rate and motion is half of his. The route through the check does better on both
counts: ask for motion, lint, repair (see `bench/repair-keep-motion/`). That is the first place
in this project where the check beats the sentence.
