# Base rates across the new corpora: predictions, written before any measurement

The corpora in `corpora/` were collected today and nothing has been counted on them. The script
`rates.py` will run the shipped checks and measures over every file that loads. Parallels are counted
the way section 3 of RESULTS.md counts them (adjacent cells, both voices move, not after a note held
two beats), per 1,000 such moves, on files with 3 to 6 pitched parts, parts ordered by mean pitch.

| Prediction | Odds |
|---|---|
| Bach chorales (now ~365 four-part): parallel fifths between 0.4 and 1.5 per 1,000 (the 36 gave 0.7 to 1.1) | 70% |
| Shape-note (Sacred Harp etc.): parallel fifths at least 5 per 1,000, i.e. model-like or worse | 80% |
| Shape-note: median "beats with no third" above 16%, the cut that caught every planted hollow cadence | 75% |
| Four-part hymns: parallel fifths under 2 per 1,000 | 65% |
| Palestrina and Josquin, four-part: parallel fifths no higher than Bach's rate | 55% |
| "Last chord is a triad on its bass" at least 95% in hymns AND in shape-note | 60% |
| W_LEAP fires on at least 10% of chamber and concerto movements | 70% |
| W_MONOTONE fires on fewer than 3% of fiddle tunes but more than 3% of shanties | 50% |
| At least one whole human genre trips a default warning (LEAP, MONOTONE or a parallel) in over half its pieces | 75% |

If shape-note comes out as predicted, the parallel-fifths entry needs a scope line: it is a rule
of one tradition, and the tool must say which.
