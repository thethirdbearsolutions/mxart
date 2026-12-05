# Base rates across the new corpora: results

Run on 31,151 files (172 would not load, 1 timed out). Per-file records: `rates.jsonl.gz`.
Full table: `table.txt`. Script: `rates.py`, `table.py`. Predictions: `PREDICTION.md`.

## A bug found on the way

The first run put Palestrina at 3.0 parallel fifths per 1,000 moves, four times Bach. A hand
check of three masses showed every "fifth" was Altus A3 under Tenor D4: crossed voices a
fourth apart. The check took the interval as (upper part minus lower part) mod 12 and assumed the
named upper part was above. Fixed in `mxart.py` (with a test) and in `rates.py`; everything
below is the rerun. Palestrina fell to 0.1. The earlier Bach-against-model numbers do not change
at all (0.84, 10.07, 1.17, 10.65, 2.62 before and after), because those voices rarely cross.

## Four-part writing (files with exactly four parts)

| set | pieces | parallel 5ths per 1,000 | pieces with one | parallel 8ves per 1,000 | no-third beats, median | at or over the 16% cut | last chord a triad on its bass |
|---|---|---|---|---|---|---|---|
| Palestrina | 494 | 0.1 | 3% | 0.1 | 9.4% | 11% | 99% |
| Bach chorales | 365 | 0.6 | 10% | 0.4 | 3.6% | 0.5% | 99% |
| String quartets, Haydn to Pleyel | 255 | 1.3 | 40% | 157 | 8.8% | 21% | 94% |
| Hymns | 945 | 1.9 | 14% | 14.6 | 0.0% | 6% | 94% |
| Josquin, La Rue, Ockeghem and others | 671 | 3.3 | 72% | 0.4 | 17.8% | 63% | 99.5% |
| Lute dances (pseudo-voices) | 161 | 9.1 | 36% | 33 | 36.9% | 92% | 68% |
| NES chip music (3 pitched channels + split) | 711 | 17.1 | 35% | 109 | 34.1% | 79% | 39% |
| **Shape-note** | 1,845 | **42.3** | **91%** | 69 | 31.2% | 77% | 97% |

For scale: model chorales with no instruction ran about 10, and with the one sentence about 1.2.

## Default warnings on human music (share of pieces with at least one)

| set | W_LEAP | W_MONOTONE |
|---|---|---|
| Essen folk songs (8,424) | 3% | 1% |
| Fiddle tunes (3,506) | 19% | 0.1% |
| Shanties (259) | 16% | 2% |
| Playford country dances (532) | 17% | 0% |
| Bach chorales (408) | 11% | 4% |
| Hymns (1,034) | 6% | **44%** |
| Shape-note (2,077) | 2% | 34% |
| Chamber and concerti, every genre | **72% to 100%** | 2% to 7% |
| NES chip music (5,146) | 80% | 17% |

## Predictions: 6 of 9

| Prediction | Odds | Result |
|---|---|---|
| Bach, ~365 chorales: fifths 0.4 to 1.5 | 70% | Held: 0.6. The figure from 36 chorales replicates on ten times as many. |
| Shape-note: fifths at least 5 | 80% | Held, by a wide margin: 42.3, in 91% of pieces. Four times the uninstructed model. |
| Shape-note: median no-third above 16% | 75% | Held: 31.2%. |
| Hymns: fifths under 2 | 65% | Held, barely: 1.9. |
| Palestrina and Josquin no higher than Bach | 55% | **Missed** as written. Palestrina 0.1 is far below Bach; the Josquin generation at 3.3 is five times above. They should never have been one line. |
| Last chord a triad on its bass in at least 95% of hymns and shape-note | 60% | **Missed**: shape-note 97%, hymns 94%. |
| W_LEAP on at least 10% of chamber movements | 70% | Held, and understated: 72% to 100%. |
| W_MONOTONE under 3% of fiddle tunes, over 3% of shanties | 50% | **Missed**: fiddle 0.1%, shanties 1.9%. |
| Some human genre trips a default warning in over half its pieces | 75% | Held: W_LEAP in nearly all instrumental music; parallels in 91% of shape-note. |

## What this changes

1. **Parallel fifths is a rule of some traditions, not a fault.** Palestrina 0.1, Bach 0.6,
   Classical quartets 1.3, hymns 1.9, the generation before Palestrina 3.3, shape-note 42. The
   entry must name its scope. A model writing a Sacred Harp tune *should* have them.
2. **The hollow-cadence cut is also style-bound.** It flags 0.5% of Bach and 77% of shape-note,
   63% of Josquin's generation. Open fifths are the sound of both.
3. **`W_LEAP` is wrong for instruments.** It was calibrated by guess on voices. It fires on
   three quarters or more of every chamber genre and a fifth of fiddle tunes. It should be off,
   or have a per-instrument span, outside vocal writing.
4. **`W_MONOTONE` fires on 44% of real hymns**, because a hymn alto sits on one note. Models
   were faulted for exactly this. In hymn style it is normal.
5. **Parallel octaves cannot be checked on instrumental parts as they stand**: 157 per 1,000 in
   quartets is cello and viola doubling, not a fault. The check needs to tell doubling from
   part-writing, or stay with vocal music.
6. **The tool had a real bug that only a crossing-heavy corpus could show.** Thirty-one thousand
   human pieces found in an hour what four blind packets of chorales did not.

## Not to be read from this table

- Rhythm columns for NES chip files (no tempo or bar grid in the source).
- Part-writing columns for lute and keyboard files: the "voices" are made by splitting chords.
- Quartet octave counts as anything but doubling.
- Shanties in four parts (18 files, piano accompaniments).
