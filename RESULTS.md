# What was measured, 2026-11-21

One day, one model (the composing and repairing agents were all fresh sessions of the same
model). The raw tables are in `results/`; the prompts are in `PROMPTS.md`; `python3 mxart.py
explain` has the same findings attached to the codes they belong to.

## Reference music

| Set | Pieces | Notes | Source |
|---|---|---|---|
| Bach chorales | 36 | 8,739 | music21's bundled corpus |
| Corelli trio sonatas | 146 movements | 52,880 | DCMLab/corelli note tables (organ staff left out) |
| Haydn quartets | 37, cut into 152 single-metre stretches | 245,087 | OpenScore/StringQuartets |
| Saint-Georges quartets | 6, 11 stretches | 14,901 | OpenScore/StringQuartets |
| Haydn, mixed | 12 | 10,708 | Mutopia |
| Buxtehude | 4, 6 stretches | 3,643 | Mutopia |
| Hummel, preludes op. 67 | 22 | 3,039 | craigsapp/hummel-preludes |
| Essen folk songs | 34 | 1,759 | music21's bundled corpus |

The converted files are not in this repo; `bench/human.py` and `bench/extra.py` rebuild them.
Geminiani was looked for and not found.

## 1. Warnings written from intuition ran backwards

Per 100 notes (crossings per 100 bars):

| | Clash | Off-key | Crossing |
|---|---|---|---|
| Model chorales (all 26) | 0.86 | 2.19 | 0 |
| Corelli | 2.92 | 5.00 | 36 |
| Bach | 3.16 | 4.86 | 10 |
| Saint-Georges | 4.50 | 11.19 | |
| Haydn quartets | 4.88 | 12.77 | |
| Buxtehude | 5.16 | 6.37 | |
| Hummel | 8.09 | 10.46 | |

All three are now listed only by `lint --harmony`.

## 2. Parallel fifths: a fault the model makes and the composers don't

Mid-phrase (not following a note held two beats or more), per 1,000 paired voice moves:

| | Fifths | Octaves | Pieces with a mid-phrase fifth |
|---|---|---|---|
| Bach chorales | 0.7 | 0.1 | 5 of 36 |
| Corelli | 1.4 | 0.5 | 12 of 146 |
| Model chorales, first 10 (two agents, five each) | 7.4 | 6.5 | |
| Model chorales, next 16 (one agent each) | 7.2 | 0.0 | |
| Model chorales, all 26 | 7.3 | 2.4 | 14 of 26 |

- Hand check: every flagged case in the Bach and first model batch is a true perfect fifth in
  similar motion. Half of that batch's raw hits followed a held note; they are counted apart.
- music21's `VoiceLeadingQuartet` agrees on the model chorales (14 against 13 in the batch of 16).
- The octaves figure did not replicate: it was a habit of the two agents that wrote five each.
- Outside strict part-writing the octave count is meaningless (Haydn 204, Saint-Georges 142,
  Hummel 117 per 1,000: instruments double on purpose).

## 3. Fault injection into Bach (36 chorales, 5 trials each)

Caught = the lint prints a warning it did not print for the clean chorale.

| Injected | With clash/off-key/crossing on | Default lint now |
|---|---|---|
| One voice shadows another a fifth away | | 87% |
| A bar silent in every voice | 100% | 100% |
| One note an octave off | 64% | 63% |
| One voice a semitone sharp for a bar | 99% | 9% |
| One note a semitone off | 71% | 8% |
| Two bars stuck on one pitch | 71% | 7% |
| One voice a sixteenth late for a bar | 32% | 1% |

Demoting the three warnings cost nearly all ability to see a single wrong note.

## 4. Repair: ten faulty chorales, three arms, one fresh agent per chorale per arm

17 mid-phrase parallels going in.

| | A: mxart with lint | B: same text, no lint | C: plain Python |
|---|---|---|---|
| Parallels left | 0 | 2 | 0 |
| New contrary-motion fifths or octaves (music21) | 0 | 0 | 2 |
| Note events changed per chorale | 3.5 | 3.3 | 3.4 |
| Soprano notes changed | 0 | 0 | 0 |
| Median wall time | 18 s | 54 s | 41 s |
| Tokens per run | about 79k | about 82k | about 85k |

- B named all 17 parallels correctly. Its two leftovers are one chorale (c06) where the agent
  reported an edit that is not in the file.
- C's agents each wrote a checker. Two fixes moved a note an octave, turning parallel fifths
  into fifths by contrary motion; their checkers and mxart's pass that, music21 does not.
- One contrary-motion fifth in a2 was in the original and is in all three arms.
- B's agents were asked not to write checking code; this could not be enforced.

## 5. One sentence in the brief

Same sixteen keys and briefs, plus "Avoid parallel fifths and parallel octaves between voices."

| | Mid-phrase fifths | Per 1,000 moves | Pieces with a mid-phrase parallel | music21 |
|---|---|---|---|---|
| Without (c01-c16) | 13 | 7.2 | 9 of 16 | 14 |
| With (d01-d16) | 1 | 0.6 | 2 of 16 | 2 |

Median time to compose was about 4 minutes without and about 3 with; tokens were about the same.

## 6. What the sentence did not touch

Median per voice:

| | Attacks off the beat | Bars with a new rhythm |
|---|---|---|
| Model chorales, without the sentence | 3.4% | 38% |
| Model chorales, with it | 3.4% | 38% |
| Bach | 20.4% | 69% |
| Corelli | 32.5% | 50% |
| Haydn quartets | 42.4% | 23% |
| Buxtehude | 51.6% | 76% |

(The rhythm figure falls with length, so compare it only between sets of similar length.)

Also: the "half a track on one pitch" warning fires on no voice of 36 Bach chorales, on 8
voices of the 26 chorales without the sentence (5 altos, 3 tenors), and on 3 of the 16 with it.

## 7. Found by accident

- c13's soprano enters nine bars late (a tempo event with a delay before its first note). The
  lint says nothing. Of the 30 repair agents shown the piece, one noticed. The corpus figures
  above include c13 as written.
- `grid` counts cells per bar, so a 3/4 piece needs grid 12 where a 4/4 piece needs 16.
- At a sixteenth-note grid, notes that don't fit: Bach 0%, Corelli 0.3%, Saint-Georges 5.1%,
  Buxtehude 6.1%, Haydn mixed 7.9%, Haydn quartets 11.5%, Hummel 23.8%.

## Limits

- One model, one day, one class of fault tested end to end. Ten to sixteen pieces per arm.
- No person had listened when this was written. `listen/` holds nine blind pairs (original
  against arm A's repair) for that.
- Keys for the reference music are one estimate per stretch, so off-key counts in long
  movements mostly count modulation.
- The lint's thresholds for "monotone" and "leap" are guesses.
- The scripts under `bench/` and `repair/` are as they were run, with absolute paths under
  `/home/user`. They need those edited to run elsewhere.

## 8. A person listened (added later the same day)

One listener, blind, preferred the chorale as written over its repair in 6 of 9 pairs, and
never heard a parallel fifth as wrong. The full record, the corrected reading of it, and the
questions it opened are in `listening/round1/README.md`.

## 9. A sentence for motion (2026-12-05)

"Let the lower voices move between the beats with passing notes and suspensions, as Bach's do."
Sixteen fresh chorales, prediction registered first (`bench/sentence-motion/`). Lower-voice
attacks off the beat went from 5.6% to 14.1% against Bach's 24.8%; parallel fifths went from 6.3
to 8.2 per 1,000 moves and parallel octaves from 0 to 4.4. One sentence gets a little over half
way and makes the other fault worse.

## 10. Two gaps the blind reader found in the parallel check, measured

The sibling session that reads our work blind pointed out that `W_PARALLEL_*` compares adjacent
cells only, so it misses (a) a parallel with a short rest between the two chords and (b) a
parallel between the notes on consecutive beats when something moves in between. Before adding
either check, both were counted on the corpora (`bench/gaps/gaps.py`, output in
`bench/gaps/results.txt`). Rates are per 1,000 beat-to-beat moves where both voices change.

| set | pieces | shipped check | across a rest | beat to beat |
|---|---|---|---|---|
| Bach | 36 | 1.1 (6 pieces) | 0 | 5.4 (18 pieces) |
| model, no sentence | 26 | 13.8 (19) | 0 | 1.4 (4) |
| model, fifths sentence | 16 | 1.8 (3) | 0 | 1.2 (2) |
| model, motion sentence | 16 | 18.4 (14) | 0 | 8.7 (9) |
| model, both sentences | 16 | 3.8 (6) | 0 | 4.4 (5) |

- **Across a rest**: a real hole in the code, but nothing in 110 pieces falls into it. Worth
  closing because it is cheap and a repairing model could learn to hide a parallel behind a
  rest; not worth a claim. Closed in `part_writing`, with a test (a rest of up to one beat no longer hides a parallel).
- **Beat to beat**: Bach does it in half his chorales, four times as often as the plain model
  set. It tracks how much the lower voices move, not how well the piece is written. As a
  warning it would run backwards, the same way `W_CLASH` and `W_OFF_KEY` did. Not added.

## 11. The second blind read: everything in the chord went unseen

A sibling session planted one change in each of 31 of 40 chorales (9 untouched) and I read them
blind (`relay/002-*`). I called altered or untouched correctly for 27 of 40, found all 5 planted
leaps and 5 of 6 planted parallels, and identified 0 of 20 changes that live in the chord: wrong
chord tones, cadences with the third removed, a last chord moved off the tonic, and added
passing notes (the one improvement, which I called a fault in 4 of 5 files). Read alone, the
shipped lint flagged 61% of altered files and 56% of untouched ones, because the pieces already
had parallels of their own. Four of my seven registered expectations held.

The reader also showed that my ad-hoc scan had already computed a number that separates the
hollow-cadence files (4, 4, 4, 8 "no third" beats against 0 or 1 elsewhere) and I had not used
it, having no reference for what is normal. So `describe` now reports two chord measures that
need no key, and puts them against a reference like the others:

| measure | Bach (36) | model sets (74) | on the packet, after the fact |
|---|---|---|---|
| last chord is a triad on its bass | 100% of pieces | 98.6% | 0 in 4 of 5 "ending" files, 100 in all 35 others |
| beats where the chord has no third | median 3.8%, most under 8.3% | median 3.1%, most under 10% | above 10% in 4 of 4 "hollow" files, but also in 3 wrong-note files, 1 parallel file and 1 untouched |

These were fitted with the key open, so they count as hypotheses until a fresh packet tests
them. The first looks like a check; the second is only a measure.

## 12. The third blind read: the two chord measures held; improvements stay invisible

A fresh packet of 55 chorales (20 Bach, 35 model, none seen before; 22 untouched, ten kinds of
change, four of them new), read with shipped commands only and rules fixed in advance
(`relay/003-*`). The four kinds that have a shipped line were found 12 of 12 in the right place,
including the two measures added after packet 2: "last chord is a triad on its bass" 3 of 3 with
no false alarm in 52 other files, and "no third" at a 16% cut 4 of 4 with none. The six kinds with
no line were found 0 of 21, among them all 12 improvements. Overall 30 of 55 files were called
correctly, short of the 65% I had put at 45%. Six of seven registered expectations held.

Two things to carry forward. `W_LEAP` fires on 2 of 20 fresh Bach chorales as written, so its
threshold now has a false-alarm rate. And a single file cannot show an improvement: that needs a
before and an after.

## 13. `revise`: a before and an after

Built because of section 12. `mxart revise BEFORE AFTER --against DIR` lists the notes that
changed, the warnings that went and came, and each measure that moved, saying whether it moved
toward the reference and whether it crossed the edge of the reference band.

First uses, both on material already in the repo:

- The 20 round-1 repair pairs that are still on disk (`repair/orig` against arms A, B, C): 37 notes
  changed, 36 warnings gone, 3 new. Two repairs pushed "moves by step" out of the Bach band; one
  brought "leaps" in and one brought "most-used pitch" in. So by these measures the repairs were
  close to free, which fits what the listener said: the repairs were not heard as better, and
  nothing here says they should be.
- A planted wrong-note file from packet 3 (`10c4e924` against its source): two alto notes changed,
  no measure moved, and one warning *went away* (`W_MONOTONE`, because the wrong notes broke up a
  pinned alto). A fault that reads as an improvement. `revise` shows where the change is; it does
  not yet know a chord tone from a wrong note.

Not yet tested blind. The next packet should be pairs.

## 14. The fourth blind read, in pairs: improvements become visible, and a measure rewards a fault

46 before/after pairs with the order hidden (`relay/004-*`), read with `revise`. Same or changed:
46 of 46. Which file is better, over the 34 pairs with a definite answer: right in 23, wrong in 0,
no direction given in 11. The tool's lines alone: 23 right, 2 wrong, 9 silent. Improvements named
by the tool alone: 7 of 11, against 0 of 12 with a single file in section 12. Six of seven
registered expectations held.

Three findings for the knowledge base:

- **Toward the reference is not better.** Shifting an inner voice an eighth late for one bar
  raises "attacks off the beat" into Bach's band. The tool called the damaged file the better one
  in 2 of 3 such pairs. A reference band describes; it does not approve.
- **A lazy repair looks like a clean win.** Removing a parallel by repeating the previous note
  made every warning go away and moved no measure across an edge, 3 of 3. This is
  `N_REPAIR_FLATTENS` caught in the act. `revise` now marks such notes.
- **Still no line for:** a wrong chord at the final cadence (now at least shown: `revise` prints
  both last chords), a suspension, or a wrong note that happens not to disturb a measure.

## 15. Base rates on 31,000 human pieces: the rules are styles

Five new corpora (`corpora/`), predictions first, results in `bench/genres/RESULTS.md`. Parallel
fifths per 1,000 moves in four-part writing: Palestrina 0.1, Bach 0.6 (365 chorales, replicating
the 36), Classical quartets 1.3, hymns 1.9, Josquin's generation 3.3, shape-note 42.3 (in 91% of
pieces). `W_LEAP` fires on 72 to 100% of chamber movements; `W_MONOTONE` on 44% of hymns. Six of
nine predictions held. The run also exposed a bug: crossed voices a fourth apart were counted as
fifths (fixed, tested; earlier Bach and model figures unchanged).
