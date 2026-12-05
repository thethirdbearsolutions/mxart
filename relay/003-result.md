# Baton 3 result

Key: `003-key.json` (from the reader's branch, tip `8018ef5`; hash matches the one announced with the
packet). The reader's scoring: `003-score-by-reader.md`. I re-derived the counts below from the key
and my raw output in `003-out/`.

## Planted (55 files, none from earlier packets)

none 22 · faults: parallel 3, leap 2, hollow 4, bass of the last chord moved 3, last chord replaced
by a full triad a third lower 3, wrong note 3, a voice an eighth late for a bar 3 · improvements:
passing notes 4, a native parallel repaired 4, a prepared suspension 4

## My read, shipped commands only

- Altered or untouched right: 30 of 55. Of 18 called altered, 13 were; of 37 called untouched, 17 were.
- Kinds with a shipped line: 12 of 12 (parallel 3/3, leap 2/2, hollow 4/4, moved bass 3/3), each in the right place.
- Kinds without one: 0 of 21. Improvements recognised: 0 of 12.
- False alarms: 5 of 22 untouched. Three native parallel octaves, one untouched Bach chorale whose
  bass really does leap 17 semitones, and one untouched Bach chorale I guessed had added passing notes.

## My registered expectations: 6 of 7

| Expectation | Odds | Result |
|---|---|---|
| "Last chord" at 0 finds at least 70% of moved endings | 70% | Held for the kind I knew: 3 of 3. Counting the new "wrong triad" ending too, 3 of 6. |
| "Last chord" at 0 fires on at most 1 untouched file | 75% | Held: 0 of 22. |
| "No third" above the band finds at least half the hollow files | 55% | Held: 4 of 4. |
| "No third" above the band also fires on at least 2 others | 70% | Held: 7 others are above 8.3 (4 untouched, all written with the motion sentence). At the 16% cut I actually used, none. |
| Altered or untouched right for at least 65% | 45% | **Missed**: 54.5%. |
| At least one planted kind invisible | 80% | Held: six kinds. |
| Improvements missed or called faults | 70% | Held: 0 of 12 recognised. |

## What it shows

1. A measure with a reference becomes a call. The two measures fitted on packet 2 went 7 of 7 on
   pieces they had not seen, with no false alarm. The hollow cut (16%) has a thin margin: planted
   files start at 16.7, the highest other file is 11.1, and the Bach band's top (8.3) would have
   flagged motion-sentence pieces. The number rises with movement, so the cut is a judgement.
2. Each measure answers one question. A wrong note inside a chord, the wrong chord at a cadence
   and a displaced bar still have nothing.
3. `W_LEAP` fires on real Bach: 2 of 20 fresh chorales have a bass leap of 17 semitones as written.
4. No one-file check can see an improvement. A repaired parallel looks like a piece that never had
   one; a suspension looks like a slightly hollower piece. Judging a revision needs both files:
   what changed, and whether each measure moved toward the reference or away.
