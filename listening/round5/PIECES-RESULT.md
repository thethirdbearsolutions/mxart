# Round 5: the 24 model pieces, measured before anyone listened

Numbers in `measure.txt` (from `measure.py`; corpus medians from `profile.json`). All 24 pieces passed
`check` first time. Scored against the piece predictions in `PREDICTION.md`:

| Prediction | Odds | Result |
|---|---|---|
| Tunes: informed closer than plain on step %, third %, notes per bar, in at least 2 of 3 | 70% | **Held.** Step: jigs 57 vs 29 (corpus 50), reels 44 vs 35 (corpus 48). Thirds: jigs 29 vs 46 (corpus 26); reels barely moved, 45 vs 47 (corpus 29). Notes per bar: reels closer, jigs slightly further. |
| Uematsu: informed have busy second voice and detached leaping bass; plain mostly have a second voice slower than the tune | 60% | **Failed.** The informed half held (bass sounding 69 to 78% of the time against the corpus 75%; plain 92 to 100%). But the plain pieces did not write a slow second voice: they wrote a much faster one, 5 to 10 notes a second of arpeggio against the corpus 3.5. The informed pieces came down to 4.2 to 4.6. |
| At least 2 of 4 plain Uematsu pieces add drums or chords | 25% | Did not happen. None did. |
| Piano: informed closer on beats with a 2nd or 7th, beats with no third, repeated top notes, in at least 2 of 3 | 70% | **Held**, 2 of 3. 2nd or 7th: 49% vs 22% (corpus 44). Repeated top notes: 34% vs 23% (corpus 33). No third: informed went past the corpus, 42% vs 25% (corpus 30). |
| Some informed piece overshoots a named measure | 60% | **Held.** Tunes: the brief said one rhythm fills about half the bars; informed pieces put it in 81% (jigs) and 75% (reels) of bars, further from the corpus (54, 44) than the plain ones (62, 47). Piano: no-third beats, above. |

Also seen, not predicted: plain piano pieces never leave the scale (0% of notes outside it; corpus 18%,
informed 6%) and never keep a bass note from one bar to the next (0%; corpus 35%, informed 18%). Plain
Uematsu tunes sit a fourth higher than the corpus (median pitch 79 to 81 against 74).

The human clips, the clip order and the key stay out of the repository until the listener has finished.
The script that picks the human excerpts and shuffles the order (`build.py`) is held back with them.

Benches (private pages, answers in each page's store):
tunes https://claude.ai/artifact/AvqPBt1sTZTMHTQVqULn8h (t01 to t12),
Uematsu https://claude.ai/artifact/U9Pbf52Le6nvQxsxUWNTrm (u01 to u12),
piano https://claude.ai/artifact/5cfaJ42ujYyqMDETxvosiZ (p01 to p12).
Per clip: who, rating, fits, known, notes. Overall: setup, know, sure, apart, notes.

Known weaknesses of the benches: human excerpts in the Uematsu and piano benches are openings that fade
out, while model pieces end, which is a tell; the reference reels were restricted to 32-bar tunes with
no pickup; the piano synthesiser has no pedal; Uematsu's own tracks may simply be recognised.
