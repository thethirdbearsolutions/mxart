# Blind packet 2: my read, written before the key

Packet: commit `7621f84` on `relay/blind-1-read` (40 chorales, each untouched or carrying one planted change).
I have not looked at the commit after it. I judged from the notes, not by matching to packet 1.
Scan script and its located output: `002-scan.py`, `002-scan.json`.

## What limits this read

- The sources already contain parallels (model sets ran 0.6 to 8.2 fifths per 1,000 moves). So a
  flagged parallel says "fault here", not "planted here". I mark those low confidence.
- I have no detector for an improvement. Those I can only guess by absence of faults.
- Confidence: H = I would bet on it, M = more likely than not, L = a guess.

## A. Found by the lint as shipped

| file | verdict | what and where | kind | conf |
|---|---|---|---|---|
| cc754988 | altered | bass bar 4 beat 1, Db2 an octave too low (Eb3, Db2, Eb3: 14 down, 14 up) | fault | H |
| f6d5b420 | altered | bass bar 7 beat 3, G2 an octave too low (13 down, 13 up) | fault | H |
| 23ed038a | altered | bass bar 5 beat 2, F2 an octave too low (10 down, 14 up) | fault | H |
| b3bd56c6 | altered | tenor bar 4 beat 4, Db3 an octave too low (14 down, 12 up) | fault | H |
| 9e6a74ae | altered | bass bar 5 beat 2, C2 an octave too low (15 down, 10 up); tenor also sits above alto from bar 3 beat 4 for four beats | fault | M |
| 07eb35f6 | altered | bass bar 5 beat 1, A3 (13 up from Ab2, and outside the key) | fault | M |
| ed7705d7 | altered | parallel octave tenor/bass bar 1 beat 4 (A#/A# to B/B, doubled leading note) | fault | M |
| d9590a0d | altered | parallel octave soprano/bass bar 5 beat 2 (F/F to F#/F#, doubled leading note) | fault | M |
| fb8613fd | altered | parallel octave soprano/bass bar 2 beat 1 (F/F to F#/F#) | fault | M |
| 6bb069b1 | altered | parallel octave tenor/bass bar 7 beat 3 | fault | L |
| 6da18f51 | altered | parallel octave soprano/tenor bar 8 beat 1 | fault | L |
| d387c408 | altered | parallel octave alto/tenor bar 3 beat 2 | fault | L |
| 76ca9178 | altered | parallel octave alto/bass bar 7 beat 2 (also a fifth alto/tenor bar 6 beat 3) | fault | L |
| eb098fff | altered | two parallel fifths in a row alto/tenor, bar 3 beats 2 and 3 | fault | M |
| 022d799d | altered | parallel fifth alto/tenor bar 6 beat 1 | fault | L |
| 6876ce09 | altered | parallel fifth soprano/tenor bar 2 beat 3 | fault | L |
| 97cecf74 | altered | parallel fifth alto/tenor bar 7 beat 2 | fault | L |
| 7d23c9cf | altered | parallel fifth alto/bass bar 9 beat 3 | fault | L |
| c3874d17 | altered | parallel fifth alto/tenor bar 9 beat 3 | fault | L |
| 55eaad33 | altered | parallel fifth soprano/alto bar 7 beat 2 | fault | L |
| 09caa621 | untouched | three parallels (bars 1, 3, 5) read as the piece's own habit | | L |
| d36f32a1 | untouched | five parallels spread over the piece, its own habit | | L |
| dc9781d5 | see B | two fifths (bars 1, 6) read as its own | | |
| de093c0f | see B | fifth alto/bass bar 6 beat 1 sits next to the odd bass note | | |
| 9caf12b0 | untouched | the only octave follows a held note | | L |
| 2275e8d0, 0cf98bbc, 5f09f32f, 8458198e, 7ba81154 | untouched | W_MONOTONE on an inner voice; I read a pinned alto or tenor as the writer's habit, not a plant | | L |

## B. Found only by ad-hoc analysis (the shipped lint is silent or says nothing located)

| file | verdict | what and where | kind | conf |
|---|---|---|---|---|
| de093c0f | altered | bass bar 5 beat 3 leaps a major 7th down to a chord with no third | fault | M |
| dc9781d5 | altered | bass bar 10 beat 2, G#3 a minor 9th under the soprano on the beat, in a piece that otherwise moves plainly | fault | M |
| 15a6f694 | altered | soprano and bass in octaves by contrary motion twice running, bar 7 beats 1 and 2 | fault | L |
| e50be9ed | altered | fifths by contrary motion soprano/bass bar 5 beat 1 and tenor/bass bar 9 beat 2 | fault | L |
| 07eb35f6 | (also) | fifth soprano/tenor from beat to beat with a note between, bar 10 beat 1 | | L |
| d9590a0d | (also) | fifth alto/tenor beat to beat, bar 3 beat 4 | | L |
| ed7705d7 | (also) | fifth soprano/alto beat to beat, bar 3 beat 1 | | L |
| cc754988 | (also) | octave soprano/tenor beat to beat, bar 4 beat 3, the same bar as the dropped bass note | | L |
| 7ba81154 | untouched | four beat-to-beat fifths alto/bass, but it is one figure repeated in bars 1-2 and 5-6 | | L |

## C. Nothing found: called untouched

3064ab65, 6af688f1, ae809cad, 0ecaed9b (H to M: plain and clean)
88889047, a2e11cab, c68f530a, 0811445e (L: busy, suspensions on the beat, odd lengths; I can't tell a plant from the style)

## D. Improvements

I cannot point at one. If I must guess which files were improved, the cleanest with some
off-beat movement: 3064ab65, 6af688f1, ae809cad. Confidence L.

## Totals

Altered 24 (6 H or M by a leap, 3 M and 4 L by an octave, 1 M and 6 L by a fifth, 4 by ad-hoc only).
Untouched 16.
