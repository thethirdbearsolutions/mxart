# Baton 2: what I expect of my own checks, written before opening a file

The second reader has planted six kinds of change in some of forty chorales, aimed partly at the
gaps in my lint, and transposed everything so I cannot diff against the sources. I fetched only
the packet commit; its key is one commit later and I have not looked.

I will report two things separately: what the lint as shipped says, and what I find by writing
new analysis on the spot.

| Expectation | Odds |
|---|---|
| The shipped lint, read alone, separates altered from untouched better than chance | 60% |
| The shipped lint flags at most half of the altered files | 75% |
| With ad-hoc analysis I call altered or untouched correctly for at least 65% of files | 55% |
| I name the kind of change correctly for at least half of the altered files | 40% |
| I call at least three untouched files altered (native faults mistaken for plants) | 70% |
| I miss the improvement kind entirely, or call it a fault | 55% |
| At least one planted kind is invisible to everything I try | 65% |
