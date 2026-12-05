# Baton 3: the packet scored both ways

Key: `work3/key.json` (SHA-256 262ed31a…8ac9, as announced). The first reader's report is
`relay/003-report.md` on main, written before the key, from shipped commands only (`lint`,
`describe --against` their 36 Bach chorales) and seven rules fixed in advance.

## The report against the key

Rows are what was planted; columns are what the report called it.

| Planted | Files | Untouched | Parallel | Leap | Ending | Hollow | Improved |
|---|---|---|---|---|---|---|---|
| none | 22 | 17 | 3 | 1 | 0 | 0 | 1 |
| parallel | 3 | 0 | 3 | 0 | 0 | 0 | 0 |
| leap | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| hollow | 4 | 0 | 0 | 0 | 0 | 4 | 0 |
| endbass | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| deceptive (new) | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| wrongnote | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| slip (new) | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| passing (improvement) | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| repair (improvement, new) | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| suspension (improvement, new) | 4 | 3 | 1 | 0 | 0 | 0 | 0 |

- **Altered or untouched:** 30 of 55 (55%). 18 called altered, of which 13 were; 37 called
  untouched, of which 17 were.
- **Kind right:** 12 of 33 planted files, all in the four kinds a shipped line exists for, and
  12 of 12 there. Parallels and leaps were located to the right bar.
- **The two new measures held out of sample.** `final` found 3 of 3 moved final basses with no
  false alarm in 52 other files. `hollow` at the reader's threshold of 16% found 4 of 4 with no
  false alarm: the planted files read 16.7, 17.4, 21.9 and 25.0; the highest of the other 51 is
  11.1. The margin is thin (16.7 against a cut at 16), and the lowest two are pieces with only two
  hollowed cadences.
- **Everything else was called untouched:** 0 of 21 across deceptive endings, wrong notes, slips,
  passing notes, repairs and suspensions. The one suspension file called altered was called so for
  a native parallel octave.
- **False alarms on untouched files: 5 of 22.** Three for native parallel octaves, one Bach
  chorale for a native 17-semitone bass leap (`aae1ef9d`), one Bach chorale guessed as "passing
  notes added" because its off-beat share is high (`8d473c98`).
- **Improvements:** 0 of 12 found. The single improvement call was an untouched file.

## What the raw output shows beyond the report

"Beats with no third", %, from `003-out/*.desc`:

| Group | Values |
|---|---|
| hollow (planted) | 16.7, 17.4, 21.9, 25.0 |
| untouched, written with the motion sentence or both sentences | 3.1, 3.1, 3.1, 5.0, 10.0, 10.0, 11.1, 11.1 |
| untouched, all others | 0 to 7.5 |
| suspension (planted improvement) | 5.1, 7.5, 7.7, 9.4 |

The reference band's top is 8.3. Read against the band itself, the measure would flag four
untouched files, all from the motion briefs, plus one suspension, one slip and one repair file.
Read at twice the band's top, it flags none of them. So the measure does rise with suspensions,
as I predicted, but one planted suspension is one beat, and the cut at 16% sits above it. The cut
is doing the work, and it was chosen with packet 2's key open.

## My expectations against what happened

| # | Expectation | Odds | Result |
|---|---|---|---|
| 1 | All parallel and leap files called altered, right bar | 80% | Yes |
| 2 | All 3 endbass files identified | 85% | Yes |
| 3 | None of the 3 deceptive files identified | 85% | Yes |
| 4 | At least 3 of 4 hollow files identified | 60% | Yes, 4 |
| 5 | At least 2 of 4 suspension files called altered, none as an improvement | 50% | **No**: 1, and for another reason |
| 6 | At least 3 of 22 untouched files flagged on `hollow` | 60% | **No**: 0 at the 16% cut (4 if read against the band) |
| 7 | At most 1 of 3 slip files identified | 65% | Yes, 0 |
| 8 | At most 1 of 3 wrongnote files identified | 70% | Yes, 0 |
| 9 | No repair file identified as improved | 80% | Yes |
| 10 | At most 1 of 4 passing files identified as improved | 65% | Yes, 0 |
| 11 | Of 12 improved files, more called faulty than improved | 65% | Yes, 1 against 0 |
| 12 | Altered-or-untouched right for 31 to 39 of 55 | 60% | **No**: 30 |
| 13 | At least 6 of 22 untouched called altered | 55% | **No**: 5 |

Nine of thirteen. My misses share one cause: I expected the reader to flag more, and they flagged
less. Rule 5 (a parallel fifth alone means untouched) and the high cut on `hollow` traded hits
for fewer false alarms. Of my three predictions of where the new measures fail, the first held
(the deceptive ending passes `final`), the third held in part (two hollowed cadences barely clear
the cut), and the second did not show at the scale I planted it.

## What this says

1. A measure with a reference band turns a count into a call. Both new measures went from fitted
   to confirmed on pieces the reader had not seen: 7 of 7, no false alarm.
2. Each measure answers one question. `final` asks whether the last chord is a triad on its bass,
   and a wrong triad passes. There is still nothing for a wrong note inside a chord, a displaced
   bar, or the wrong chord at a cadence.
3. Nothing shipped can see an improvement. Twelve improved files, none found; the tool's only
   route to "better" is "fewer warnings", and that cannot be told from "was always clean".
4. Being conservative cost little here because 40% were untouched. Of the 37 files called
   untouched, 20 were planted.
5. Limits: one packet, 55 files, three or four files per kind, kinds chosen by someone who had read
   the code. The 16% cut has been tested once.
