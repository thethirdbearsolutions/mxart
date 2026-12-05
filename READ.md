# Blind read 1

Second reader, working only from the notes in `sets/`. Scripts are in `work/`; every number below
comes from one of them (named in brackets). I could not listen, and I did not look at other
branches, history, sessions or the web.

## 1. How the four sets differ

Method in one paragraph: each file is cut into "slices" (every moment any voice attacks) and
"beats" (every quarter). Key is a Krumhansl profile fit on duration-weighted pitch classes. Chords
are the pitch-class set sounding on each beat, matched to triads and sevenths. Phrase ends are
soprano notes of two beats or more, or notes followed by a rest.

| Measure (mean per piece unless noted) | W | X | Y | Z | script |
|---|---|---|---|---|---|
| Bars | 8.6 | 7.5 | 9.8 | 9.4 | basics |
| Pieces in 3/4 | 2 | 0 | 3 | 1 | basics |
| Pieces ending on the tonic of the best-fit key | 12 | 3 | 12 | 12 | harm |
| Minor pieces ending with a major third | 5 of 6 | n/a (don't close) | 6 of 6 | 6 of 6 | form |
| Notes shorter than a beat | 7% | 30% | 8% | 19% | metrics |
| Slices where all four voices attack together | 86% | 55% | 79% | 53% | metrics |
| Soprano's share of the sub-beat notes | 14% | 18% | 20% | 2% | metrics |
| Repeated notes, alto / tenor | 29% / 29% | 25% / 22% | 25% / 24% | 17% / 14% | metrics |
| Out-of-key note time | 2.1% | 7.0% | 2.2% | 2.8% | metrics |
| Beats that are no triad or seventh | 0.5% | 9.4% | 1.7% | 9.0% | metrics |
| Time with a 2nd, 7th or tritone sounding | 18% | 34% | 22% | 33% | metrics |
| Prepared suspensions on the beat, resolved down (set total) | 1 | 13 | 1 | 22 | nct |
| Six-four chords on beats (set total) | 27 | 6 | 29 | 29 | faults |
| Outer voices in similar motion | 39% | 22% | 42% | 40% | metrics |
| Soprano bars that are `q q q q` or `q q h` | 71% | 38% (`q q q q` only) | 51% | 82% | form |
| Distinct soprano bar rhythms in the set | 13 | 26 | 16 | 11 | form |
| Bars that exactly repeat an earlier bar | 0% | 6.5% | 0% | 0% | form |
| Beats between phrase ends: share that are 6 or 8 | 78% | 26% | 77% | 87% | cadence |
| Phrase ends that are V–I or stop on V | 34 of 50 | 15 of 39 | 35 of 61 | 5 of 55 labelled | cadence |

The picture in words:

- **X is a different kind of object from the other three.** Twice the rhythmic activity, spread
  evenly over all four voices; three times the chromaticism; irregular phrase lengths; one piece
  (`af41954b`) repeats bars 1–4 literally as 5–8; and nine of twelve stop somewhere other than
  the tonic; four have mid-file rests and two have odd lengths (6.25 and 7.25 bars). These read as
  excerpts cut out of longer pieces by bar count, not as pieces written to be 8 bars long.
- **W, Y and Z share one hand.** All 36 start and end on the tonic, soprano on the tonic at the
  end, every minor piece but one takes a Picardy third. The phrase is nearly always two bars,
  `q q q q | q q h`, with a cadential six-four before most cadences (about 2.3 per piece against
  0.5 in X). The cadence goals follow one plan: tonic or dominant, then V via V/V or the relative
  major, then vi or a second half cadence, then a perfect cadence. Soprano lines open the same way
  across sets (best cross-set interval-sequence matches 0.75–0.84, `match.py`) but no melody is
  literally shared.
- **W versus Y**: nearly the same texture. W is slightly barer (more inner-voice repeated notes,
  nearly half its eighth notes in the bass) and much cleaner (table in §2). Y is longer, has more
  3/4, and three Y files (`68998161`, `c49b01c7`, `dac68e63`) cut every phrase-end chord to 1.75
  beats, leaving a sixteenth rest. No other set does that.
- **Z is the W/Y skeleton with decoration added to the lower three voices.** The soprano is the
  plainest of all four sets (82% template bars, 2% of the eighths) while alto and tenor move, and
  the cadence arrivals carry 4–3 style suspensions, which is why my labeller fails on 28 of its 55
  phrase ends. Z matches X on surface dissonance statistics (9% non-chord beats, 33% dissonant
  time) without matching its rhythm or harmonic range.

## 2. What is wrong in each set

Counts are set totals over 12 pieces (`faults.py`, `summary.py`, `nct.py`). "Strict" parallels are
between adjacent slices, both voices moving the same way.

| Fault | W | X | Y | Z |
|---|---|---|---|---|
| Strict parallel 5ths | 2 | 0 | 9 | 16 |
| Strict parallel 8ves | 1 | 0 | 0 | 10 |
| Pieces with no strict parallel | 9 | 12 | 5 | 2 |
| Parallels between soprano and bass | 1 | 0 | 1 | 5 |
| Beat-to-beat parallels hidden by a passing note | 1 | 7 | 0 | 10 |
| Direct 5th/8ve, outer voices, soprano leaping | 4 | 0 | 9 | 13 |
| Doubled leading tone in a dominant chord | 0 | 0 | 1 | 4 |
| Voice crossing (slices) | 0 | 17 | 0 | 0 |
| Voice overlap | 1 | 16 | 5 | 5 |
| Soprano–alto or alto–tenor wider than an octave | 5 | 2 | 2 | 0 |
| Tritone or 7th-plus leaps | 2 | 7 | 0 | 1 |
| Dissonance on the beat left or reached by leap | 0 | 5 | 0 | 11 |
| Does not end on its tonic | 0 | 9 | 0 | 0 |

One located example each:

- **W** — `06a74563`, bar 6 beats 2–3, soprano and tenor: A4/A3 to B4/B3, parallel octaves. W's
  more general fault is not an error: it is inertness. Inner voices repeat notes, and 86% of
  attacks are block chords.
- **X** — `7f045eca`, bar 7 beat 1, all voices: the file stops on an A-flat major chord (Ab2, Eb4,
  C4, C5) one beat into a bar, in a piece that sits in F/B-flat. The part-writing itself is the
  cleanest here: zero strict parallels in 535 slices. Its crossings (for example `3edf70c8` bar 8
  beat 2, alto D4 under tenor F#4) and its seven beat-level fifths between alto and tenor or bass look
  like the licences of a practised writer, not slips. The fault is in how the excerpts were cut.
- **Y** — `c88a6a37`, bar 1 beats 1–2, soprano and bass: D5/G3 to B4/E3, parallel fifths in the
  outer voices at the opening. Seven of twelve pieces have at least one strict fifth.
- **Z** — `4d253cf6`, bar 6 beats 1–2, soprano and bass: Bb4/Eb3 to A4/D3, parallel fifths; the
  same piece has four more parallels and a doubled leading tone (bar 5 beat 1, A in soprano and
  bass). `403bed57` has six parallels, four of them octaves with the soprano. Nine of Z's 26 fall
  across a phrase boundary, which some teachers excuse; 17 do not.

## 3. Ranking

**X > W > Y > Z.**

- X first, high confidence (about 85%). Independent voices, real suspensions, harmonic range,
  phrase lengths that vary, no parallels. Its one large defect, not closing, belongs to the
  excerpting. If "as music" means "as a complete piece you could perform", nine X files fail that
  and W would win; I am ranking the writing.
- W over Y, moderate confidence (about 70%). Same style and same plainness, but W has a third of
  the parallels and three quarters of its pieces are clean.
- Y over Z, low confidence (about 55%). Z is the more interesting texture and its suspensions are
  mostly prepared and resolved (22 of them). But it has 26 strict parallels, ten of them octaves,
  five in the outer voices, four doubled leading tones and eleven leapt dissonances. A careful
  musician marks those first. A listener who weighs liveliness over correctness would put Z second.
  I cannot hear which matters more at this tempo.

## 4. Guess at the sources

- **X: real chorales in the Bach manner (most likely Bach's own), cut to the first or some middle
  7–8 bars.** Evidence: literal repeat of a four-bar Stollen, pickup-shaped lengths, mid-phrase
  endings, crossing voices, zero parallels. Less likely: samples from a model trained on that
  corpus. I would expect at least a few strict parallels from one.
- **W, Y, Z: one generative author (a language model writing to a brief) under three conditions.**
  - W: written with a checker or revision loop for part-writing faults, or with an instruction to
    keep it simple. Cleanest, barest.
  - Y: the unassisted baseline. Same plan, no check; the sixteenth-rest phrase breaks in three
    files suggest a slightly different rendering path or prompt.
  - Z: asked to make it more like the real thing (add passing notes and suspensions to the inner
    voices) without a checker, or decorated in a second pass over a plain draft. The soprano being
    untouched while the lower voices move points to a second pass.
- I am fairly sure of X versus the rest and of "same author" for W/Y/Z. The assignment of
  conditions to W, Y and Z is a guess.

## 5. Three checks to build next

1. **A formula detector across a set.** Per piece: phrase-length sequence, soprano bar-rhythm
   sequence, and cadence-goal sequence, then the entropy of each across the set. It would catch
   what the fault counts miss: W, Y and Z are 36 fillings of one template. A set can score zero
   faults and still be one piece written twelve times.
2. **A dissonance ledger with phrase context.** Every non-chord tone and chord seventh labelled by
   preparation, metric position and resolution, with parallels split into "inside a phrase",
   "across a cadence" and "created by the decoration" (present in the slice texture, absent when
   the eighths are stripped back to beats). It would say whether Z's faults come from the
   decoration or sit in the skeleton, and it would replace my chord labeller, which gives up at
   exactly the suspended cadences that matter.
3. **A voice-independence measure.** Per voice pair: onset coincidence, contour correlation, and
   the share of time one voice moves while the other holds; plus melodic interest of each inner
   voice (repeated-note share, range used, whether it has a peak). It would separate X from Z,
   which my surface dissonance numbers do not, and would put a number on W's inertness.

## 6. Looked for and not found

- **Shared melodies across sets** (the same tune harmonised four ways). None; only family
  resemblance among W/Y/Z.
- **File-level tells**: tempo, velocity, resolution, track order and overlaps are identical
  everywhere. Only Y's 1.75-beat notes and X's rests and odd lengths leak anything.
- **Range trouble**: almost none (W's `1ab6c23e` bass touches Eb2; X's `41174c12` has a C2).
- **Augmented seconds** in minor: none in any set.
- **Modulation that sticks** in W/Y/Z: none. Tonicisations of V, III and vi last one cadence.
- **A melodic climax handled differently by set**: the top soprano note is hit 1.3–1.8 times in
  W/Y/Z and 2.7 in X; too noisy to use.
- **A difference in chord vocabulary or root motion among W/Y/Z**: none worth reporting (chord
  entropy 2.8–3.0 bits, falling-fifth root motion 32–39% in all four).

## Where I am unsure

- Key finding on X's excerpts is weak (fit 0.77–0.96), so its cadence labels and "ends off tonic"
  count are approximate; by eye at least eight of the twelve do not close.
- My six-four subtyping broke on Z's decorated cadences, so I report only totals.
- Parallel counts depend on slicing. A different treatment of held notes and passing eighths would
  move Z's number most, by perhaps a quarter either way.
- Twelve pieces per set is small. W-versus-Y on parallels (3 against 9) is suggestive, not secure.
