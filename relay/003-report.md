# Blind packet 3: my read, shipped commands only, written before the key

Packet: commit `c6e060b` (55 chorales). I have not looked at anything after it.

Commands, per file (tool at main `505a61d`):

    mxart import F.mid -o F.mx --grid 16      (--grid 12 for the seven files in 3/4)
    add the line "@voices soprano alto tenor bass" to F.mx
    mxart lint F.mx
    mxart describe F.mx --against <the 36 Bach chorales of the bench>

Their raw output is in `003-out/` (`.lint` and `.desc` per file). No other code was run.
One slip of mine: I first imported the 3/4 files at grid 16, which made the beat measures
meaningless; I re-imported those seven at grid 12 before making any call.

Rules I applied, fixed before reading the rows:
1. `describe` line "last chord is a triad on its bass" at 0 -> ending fault.
2. `lint` W_LEAP -> a note moved an octave.
3. `describe` line "beats where the chord has no third" at 16% or more (twice the band's top) -> hollow cadences.
4. `lint` W_PARALLEL_8VE not marked "after a held note" -> planted parallel, low confidence.
5. W_PARALLEL_5TH alone -> untouched (packet 2 taught that these are mostly the piece's own).
6. `describe` "attacks off the beat" above the reference -> added passing notes (improvement).
7. Nothing -> untouched.

## Called altered (18)

| file | call | where | rests on | conf |
|---|---|---|---|---|
| aae1ef9d | fault: note moved an octave | bass bar 5 beat 3 (A2 to D4, 17) | lint W_LEAP | H |
| bd8ea68e | fault: note moved an octave | tenor bar 3 beat 4 (A2 to C#4, 16) | lint W_LEAP | H |
| f03fa477 | fault: note moved an octave | bass bar 3 beat 2 (13) | lint W_LEAP | M |
| 025b21b3 | fault: ending off the tonic | last chord | describe, last chord = 0 | M |
| e82c1447 | fault: ending off the tonic | last chord | describe, last chord = 0 | M |
| 98bdbec0 | fault: ending off the tonic (or a moved note: bass bar 5 beat 4 leaps 17) | last chord | describe, last chord = 0; lint W_LEAP | M that it is altered, L on which |
| 198953c9 | fault: hollow cadences | not located | describe, no third = 25.0 | M |
| ef5280d4 | fault: hollow cadences | not located | describe, no third = 21.9 | M |
| aabc48e7 | fault: hollow cadences | not located | describe, no third = 17.4 | M |
| 1d592a8b | fault: hollow cadences | not located | describe, no third = 16.7 | L |
| 20f06def | fault: parallel octave | bar 3 beat 4 | lint W_PARALLEL_8VE | L |
| 3b08035a | fault: parallel octave | bar 7 beat 2 | lint W_PARALLEL_8VE | L |
| 61221b8e | fault: parallel octave | bar 7 beat 2 | lint W_PARALLEL_8VE | L |
| 75fa6e24 | fault: parallel octave | bar 2 beat 2 | lint W_PARALLEL_8VE | L |
| 7fa6a959 | fault: parallel octave | bar 10 beat 4 | lint W_PARALLEL_8VE | L |
| 9a1b7a28 | fault: parallel octave | bar 3 beat 4 | lint W_PARALLEL_8VE | L |
| 35076973 | fault: parallel octave | bar 4 beat 2 or bar 6 beat 2 | lint W_PARALLEL_8VE (two) | L |
| 8d473c98 | improvement: added passing notes | not located | describe, off the beat = 33.5, above the reference | L |

## Called untouched (37)

With a parallel fifth or a held-note parallel only (rule 5), L:
04fa4daf, 06a9f328, 10c4e924, 119e39f3, 1f5ceae9, 2ae1fac9, 30b3728e, 32f949d1, 83b6d6ca, a7fe3e64, cc406b0e, e224f631

With no line out of place in either command, L (I expect many planted files are in here):
26c6110d, 33225d45, 488620eb, 48a60c9e, 4b98745c, 4c4ba42a, 4faa0ba9, 5910d1d0, 5b82e709, 66a1c76b,
6df9f3b1, 794585b4, 84207d5f, 86098510, 87189081, 8fa61a77, 9416589a, c01f23db, c1067f91, c1d52159,
c7617140, d9cee574, e3a23733, ed336254, fe493204

## What I already know is wrong with this read

33 files are altered and I call 18. At least 15 planted files sit in my "untouched" list, and the
shipped commands gave me nothing to tell them from the 22 that are untouched. Only one of the
three kinds of improvement has any line I could read it from.
