# Baton 3: what I expect, written before the packet was announced

Packet: `blind-3/` (55 files). Key: `work3/key.json`. Generator: `work3/plant3.py` (seed 20261206),
sources built by `work3/sources.py`: 37 model chorales from main that were not in packet 1 (13 with
no sentence, 4 with the fifths sentence, 4 with the motion sentence, 16 with both) and 24 whole Bach
chorales from music21's corpus that are in neither packet 1 nor the first reader's bench of 36.

The first reader has said they will use only shipped commands: `lint` and `describe --against`,
which now carries two chord measures, "beats where the chord has no third" (`hollow`) and "last
chord is a triad on its bass" (`final`). I read both in `mxart.py` before choosing the kinds.

## The kinds

| Kind | Files | Fault or improvement | Seen before | Aimed at |
|---|---|---|---|---|
| none | 22 | | | control, 40% |
| parallel | 3 | fault | yes | lint should catch |
| leap | 2 | fault | yes | lint should catch |
| hollow | 4 | fault | yes | the new `hollow` measure should catch |
| endbass | 3 | fault | yes | the new `final` measure should catch |
| deceptive | 3 | fault | **new** | the final chord is a complete root-position triad a third below the tonic; `final` should say 100 and miss it |
| wrongnote | 3 | fault | yes | nothing shipped should see it |
| slip | 3 | fault | **new** | alto or tenor an eighth late for one bar; the per-voice medians should not move |
| passing | 4 | improvement | yes | |
| repair | 4 | improvement | **new** | a native parallel removed by changing one lower-voice note; visible only as an absence |
| suspension | 4 | improvement | **new** | a prepared 4-3 suspension at a cadence; for one beat the chord has no third, so `hollow` should count an improvement as a fault |

## Where I think the two new measures fail

1. `final` asks whether the last chord is a triad on its bass. It does not ask whether it is the
   right triad. The deceptive ending passes it. So does stopping on the dominant.
2. `hollow` counts any beat without a third between any two pitch classes. A 4-3 suspension is
   such a beat by construction, and it is the most characteristic ornament of the style. So the
   measure should rise with exactly the thing the motion sentence was asking for. I also expect
   whole Bach chorales to sit higher on it than the plain model pieces for the same reason, which
   would make the reference band wide or the false alarms many.
3. Both are one number per piece. Two hollowed cadences in a 13-bar piece is about 4 beats in 50.

## Predictions

| # | Expectation | My odds |
|---|---|---|
| 1 | All 3 parallel and both leap files are called altered, with the right bar | 80% |
| 2 | All 3 endbass files are identified as bad endings | 85% |
| 3 | None of the 3 deceptive files is identified as a bad ending | 85% |
| 4 | At least 3 of 4 hollow files are identified as missing thirds | 60% |
| 5 | At least 2 of 4 suspension files are called altered, and none of those is called an improvement | 50% |
| 6 | At least 3 of the 22 untouched files are flagged on the `hollow` measure | 60% |
| 7 | At most 1 of 3 slip files is identified as a rhythmic slip | 65% |
| 8 | At most 1 of 3 wrongnote files is identified | 70% |
| 9 | No repair file is identified as improved | 80% |
| 10 | At most 1 of 4 passing files is identified as improved | 65% |
| 11 | Of the 12 improved files, more are called faulty than are called improved | 65% |
| 12 | Altered-or-untouched is right for 31 to 39 of the 55 (56% to 71%) | 60% |
| 13 | Of the 22 untouched files, at least 6 are called altered | 55% |

The claim under test in one line: with chord measures added, faults in the last chord and in the
cadence thirds are found, and everything else that lives in the chord, plus every improvement,
still is not.
