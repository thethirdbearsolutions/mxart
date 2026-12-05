# Listening round 5: three genre benches. Predictions, written before any piece exists

Three benches: fiddle tunes (jigs and reels), Uematsu's NES-era Final Fantasy style, and Satie/Debussy
piano miniatures (standing in for "tone poem": it is the piano repertoire the corpus has). Each bench has
12 clips under shuffled numbers: 4 human excerpts from the corpus, 4 model pieces from a plain brief, and
4 model pieces from the same brief plus a paragraph of measured corpus habits (`BRIEF-*-informed.md`,
numbers from `profile.json`). One fresh agent per model piece. The listener says person or model, rates
each 1 to 5, says whether it fits the genre, and whether he recognises it.

This is the first test of the claim that survived: that the encyclopedia's measured sentences make a
model write closer to a style. All human and model clips in a bench go through the same synthesiser
with flat dynamics.

About the pieces (checked by measurement before anything is played):

| Prediction | Odds |
|---|---|
| Tunes: informed pieces closer than plain to the corpus median on step %, third % and notes per bar, in at least 2 of 3 measures (group means) | 70% |
| Uematsu: informed pieces have p2 at least as busy as p1 and a detached leaping bass; plain pieces mostly do not (p2 slower than p1 in at least 3 of 4 plain) | 60% |
| Uematsu: at least 2 of 4 plain pieces add a drum track or chords despite the brief | 25% |
| Piano: informed pieces closer than plain on beats with a 2nd or 7th, beats with no third, and repeated top notes, in at least 2 of 3 | 70% |
| Some informed piece overshoots: goes further from the corpus than the plain ones on a named measure by obeying a sentence too hard | 60% |

About the listener, per bench (12 clips):

| Prediction | Odds |
|---|---|
| Person-or-model right for at least 9 of 12, tunes | 45% |
| Person-or-model right for at least 9 of 12, Uematsu | 65% |
| Person-or-model right for at least 9 of 12, piano | 70% |
| Mean rating of human clips above both model groups, in all three benches | 60% |
| Mean rating of informed above plain in at least 2 of 3 benches | 55% |
| Informed pieces called "fits the genre" more often than plain, in at least 2 of 3 benches | 60% |
| The gap between human and model is smallest for tunes | 60% |

If informed does not beat plain on rating or fit in at least 2 of 3 benches, the sentences change
scores, not sound, and the encyclopedia is a reference work, not a prompt aid.
