# Round 3 prediction: do the phrases need to breathe? Written before anyone listened

Committed before the listening page was published.

**Where this came from.** In round 1 the listener flagged four of nine model chorales for pacing
("a stately tune of grandeur played on a forced march") and chose "phrases and endings" as the
first thing to change. All nine have two-bar phrases ending on a two-beat note, then the next
phrase at once, in strict time. Bach marks a fermata about every 2.5 bars.

**H2.** The listener prefers the same chorale with a pause at each phrase end over the strict
version.

**Material.** Six model chorales from round 1, as the model wrote them: the four flagged for
pacing (c09, c03, c07, c06) and the two praised by name (c04, c10). Two versions each, made by
rule in `make_breath.py`:

- **strict:** as rendered in round 1.
- **breath:** at the end of every phrase except the last, one extra beat. The phrase's final
  chord is held for three quarters of it and the last quarter is silent. A phrase end is a bar
  line where the soprano's last note in the bar lasts a beat and a half or more and runs to the
  bar line or stops within a quarter-beat of it. The final chord of the
  piece is held one extra beat. No note's pitch changes.

Eight trials: the six pairs, one repeat with the sides swapped, one identical pair. Blind, sides
balanced, same renderer.

**Predictions.** "No preference" counts against.
1. Breath preferred in at least 5 of 6. My odds: 65%.
2. Among the four flagged pieces, breath preferred in all four. My odds: 55%.
3. Asked which side feels less rushed, the listener picks breath in at least 5 of 6. My odds: 80%.

**What would count against H2.** Breath preferred in 3 of 6 or fewer. Then the pacing complaint
was about something other than time at phrase ends: phrase length, the harmony at the cadence,
or the squareness of two-bar phrases.

**Known weaknesses.** The listener knows the hypothesis and will hear which side pauses. The
pause is the same size everywhere, which a performer would not do. Six pieces, one listener, and
all six were heard in round 1, so they are familiar.
