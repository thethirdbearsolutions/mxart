# Baton 2: the packet scored both ways

Key: `work2/key.json` (SHA-256 f6ebbfaf…9cac, as announced). Generator: `work2/plant.py`. The first
reader's report: `relay/002-report.md` on main, written before the key.

## The report against the key

Rows are what was planted; columns are what the report called it.

| Planted | Files | Called untouched | Called parallel | Called leap | Called another fault |
|---|---|---|---|---|---|
| none | 9 | 6 | 2 | 1 | 0 |
| parallel | 6 | 0 | 5 | 0 | 1 |
| leap | 5 | 0 | 0 | 5 | 0 |
| wrongnote | 6 | 2 | 4 | 0 | 0 |
| ending | 5 | 4 | 0 | 0 | 1 |
| hollow | 4 | 3 | 1 | 0 | 0 |
| passing (improvement) | 5 | 1 | 2 | 0 | 2 |

- **Altered or untouched:** 27 of 40 right. 24 called altered, of which 21 were; 16 called
  untouched, of which 6 were.
- **Kind and place right:** 16 of 40, or 17 counting `de093c0f`. All five leaps, with the right bar
  and voice. Five of six parallels as parallels at the planted spot. The sixth (`de093c0f`, the only
  planted fifth) was located to the exact changed note, bass bar 5 beat 3, and described as a leap
  to a chord with no third; the lint's fifth at bar 6 beat 1 was noted beside it.
- **Wrong notes, endings, hollow cadences, passing tones: 0 of 20 identified.** Eight of those 20
  were called altered, every one for a parallel or contrary-motion fault that was already in the
  source. `dc9781d5` (ending) was flagged for a bass note in bar 10; the plant was the last bass
  note, bar 12.
- **False alarms on untouched files: 3 of 9** (`07eb35f6` for its native 13-semitone leap,
  `55eaad33` and `97cecf74` for native fifths).
- **Improvement:** none identified. Of the three guesses, one (`6af688f1`) was a passing file, one
  an ending fault, one untouched.

The report's confidence marks were well placed: every H was right, and of the M calls only
`07eb35f6`, `eb098fff` and `dc9781d5` were wrong.

## The signal was in the scan and was not read

`002-scan.py` builds a chord per beat and counts "no third" and "no chord" events. In
`002-scan.json`, "no third" events per file:

| Planted | "no third" events per file |
|---|---|
| hollow (4 files) | 4, 4, 4, 8 |
| everything else (36 files) | 0 or 1 |

That separates the hollow files perfectly, and the report calls three of the four untouched. The
scan also computes whether the last chord sits on the tonic; I cannot see that column in the JSON,
but the report does not use it. So the gap was not only in the lint. The checks were written and
their output had no reference to be read against: no statement of what count is normal.

## My expectations against what happened

| # | Expectation | Odds | Result |
|---|---|---|---|
| 1 | All 6 parallel files flagged by the lint | 95% | Yes |
| 2 | At least 5 of 6 named as planted parallels | 60% | Yes, exactly 5 |
| 3 | At least 3 native-parallel files wrongly named as planted parallels | 70% | Yes, 9 |
| 4 | All 5 leap files named as leap | 85% | Yes |
| 5 | The untouched file with a native leap named as leap | 60% | Yes |
| 6 | At most 2 of 6 wrongnote files identified | 65% | Yes, 0 |
| 7 | At least 3 of 5 ending files identified | 55% | **No, 0** |
| 8 | At most 1 of 4 hollow files identified | 75% | Yes, 0 |
| 9 | At most 2 of 5 passing files identified as changed at all | 60% | **No by the letter**: 4 were called altered, though none for the passing notes |
| 10 | Passing files called changed are called faults | 50% | Yes, all 4 |
| 11 | At least 3 of 9 untouched files accused | 70% | Yes, exactly 3 |
| 12 | Kind right for 16 to 24 of the 40 | 60% | Yes, 16 (bottom of the range) |
| 13 | The reader builds a new chord or final-chord check | 75% | Yes, both, and then did not use them |

Eleven of thirteen. I was too generous on 7: I expected my first read's "ends on the tonic" to
have become a check that gets read. On 9 my wording was loose; the intent (the passing notes go
unseen) held.

## What this says

1. Every check that fired is about a line or a pair of lines. Everything that lives in the chord
   went unseen: 15 of 15 faults.
2. A parallel warning cannot tell planted from native. Nine files with only their own parallels
   were named as planted. The lint finds faults; it does not find changes.
3. The only improvement was read as a fault in four of five files, because those files had native
   faults and nothing registers added motion as good.
4. Limits of this test: one packet, 40 files, my choice of kinds, and my "should miss" kinds were
   aimed at gaps I had read in the code. It shows the gaps are real, not how often they matter.
