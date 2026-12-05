# Blind packet 4 (pairs): my read, shipped commands only, written before the key

Packet: commit `90d6fb1` (46 pairs). I have not looked at anything after it.

Commands per pair (tool at main `a3571b6`):

    mxart revise <id>a.mid <id>b.mid --voices soprano,alto,tenor,bass --against <the 36 Bach chorales>
    mxart import + "@voices" line + mxart lint --harmony, on each file (for crossings and clashes)

Raw `revise` output per pair is in `004-out/`. In every row "a" is treated as before and "b" as after.

Two columns are kept apart, as asked: what the tool's lines say on their own (**tool**), and my
call after also reading the list of changed notes (**call**). "cannot tell" means no line gives a
direction.

Rules for the tool column, fixed before filling the table:
- a parallel (not after a held note) or leap warning that is new or gone -> the file without it
- "last chord" 100 against 0 -> the file at 100
- "no third" differing by 5 points or more, or crossing the band edge -> the lower file
- any other measure line that says "now inside the band" / "NOW OUTSIDE THE BAND" -> the file inside
- otherwise cannot tell

## Same (6)

052ad1, 0ab514, 1f8f62, ab7d20, bb29c1, f588b8: `revise` says "notes changed: 0". Confidence H.

## Changed (40)

| pair | tool | call | what changed (revise) | rests on | conf |
|---|---|---|---|---|---|
| 16c56a | a | a better | bass bar 7 beat 1 | new W_PARALLEL_8VE in b | M |
| 1e7406 | a | a better | tenor bar 3 beat 4 | new W_PARALLEL_8VE in b | M |
| f63c1a | a | a better | bass bar 11 beat 2 | new W_PARALLEL_8VE in b | M |
| ddb06c | a | a better | alto bar 3 beat 4, bass bar 7 beat 1 | new W_PARALLEL_8VE in b | M |
| dced7f | a | a better | bass bar 1 beat 3, bar 3 beat 2 | two new W_PARALLEL_5TH in b | M |
| 61de3e | b | b better | tenor bar 1, bar 5 | two W_PARALLEL_8VE gone in b | M |
| 73846d | b | b better | bass bar 6 beat 1 | W_PARALLEL_8VE gone in b | M |
| a80711 | b | b better | tenor bar 9 beat 1 | W_PARALLEL_5TH gone in b | M |
| aaf578 | b | b better | alto bars 1 and 5, bass bar 6 | three W_PARALLEL_5TH gone in b | M |
| 5217cd | a | gains and loses | four notes, tenor/bass/alto | b has 4 new parallels (2 not held) but "moves by step" 53.6 -> 65.4, now inside the band; a is the clean, flatter one | M |
| e82fc8 | a | a better | bass bar 2 beat 1, E3 to E2 | new W_LEAP in b | H |
| eace79 | a | a better | tenor bar 7 beat 3, C#4 to C#3 | new W_LEAP in b | H |
| 25efad | a | a better | bass bar 8 beat 3 | last chord 100 -> 0 | H |
| bdb61f | a | a better | bass bar 11 beat 3 | last chord 100 -> 0 | H |
| dd78b0 | a | a better | four alto/tenor notes at beat 3 of bars 2, 4, 6, 10 | no third 5.0 -> 25.0 | H |
| 9c00bd | b | b better | alto bar 7 beat 1, bar 13 beat 1 | no third 18.8 -> 6.2 | M |
| 7adac0 | b | b better | alto bar 8 beat 3, tenor bar 12 beat 4 | no third 16.7 -> 10.4 | M |
| 3aad74 | a | a better | tenor bar 5 beat 3, bar 9 beat 3 | no third 2.5 -> 7.5 | L |
| f0255f | a | a better | tenor bar 2 beat 1, alto bar 5 beat 2 | no third 6.2 -> 9.4, NOW OUTSIDE THE BAND | L |
| 6a786d | b | b better | alto bar 1 beat 3, bar 10 beat 2 | moves by step 58.2 -> 61.4, now inside the band | L |
| 4c8376 | a | a better | four passing notes removed in b | attacks off the beat 6.6 -> 3.5 away; two new W_MONOTONE in b | M |
| a2680d | a | a better | three passing notes removed in b | off the beat 5.1 -> 3.4, three measures away | M |
| f81981 | a | a better | four passing notes removed in b | note lengths NOW OUTSIDE THE BAND; off the beat 4.9 -> 1.7 | M |
| b0fc0a | cannot tell | b better | four passing notes added in b | off the beat 4.8 -> 7.6 toward, but no band edge crossed | L |
| 3e919f | **b** | a better | tenor in bar 5 moved an eighth late in b | tool: off the beat 10.3 -> 16.0, now inside the band. I overrule it: the note list shows one bar displaced, and lint --harmony counts 2 clashes in a, 5 in b | L |
| 78a0d2 | a | a better | tenor in bar 10 moved an eighth late in b | new W_PARALLEL_5TH in b (off the beat also "now inside the band", pointing the other way); clashes 5 -> 7 | M |
| 744fc2 | b | a better | tenor in bar 8 moved an eighth late in b | tool: note lengths 2.5 -> 3.0, now inside the band. I overrule: displaced bar, clashes 10 -> 13 | L |
| a6583d | cannot tell | neither | alto and tenor exchange their notes for bar 10 | same sounding notes; lint --harmony shows one W_CROSSING in b only | M |
| ab8ee2 | b | neither | alto and tenor exchange for bar 2 | tool: "leaps" NOW OUTSIDE THE BAND in b and "repeated notes" now inside, one held-note octave gone; I read it as the same sound re-voiced; crossing in a only | L |
| f93bdc | b | neither | alto and tenor exchange for bar 4 | tool: "repeated notes" NOW OUTSIDE in b, "leaps" now inside; same sound; crossings 2 in a, 1 in b | L |
| 27a34e | cannot tell | cannot tell | tenor bar 4 beat 4 held over, resolution a beat late in b | no third 6.2 -> 8.3, inside the band. Reads like a suspension; if so b is better, but no line says so | |
| 902ce4 | cannot tell | cannot tell | alto bar 8 beat 4 held over in b | no third 0.0 -> 2.1, inside the band. Same reading | |
| 95b605 | cannot tell | cannot tell | tenor bar 2 and alto bar 6 held over in b | no third 0.0 -> 6.2, inside the band. Same reading | |
| 17225a | cannot tell | cannot tell | alto bar 3 beat 2, G#4 to F4 | no warning, no measure crosses | |
| 6cf065 | cannot tell | cannot tell | tenor bar 2 beat 1, bar 7 beat 1 | "measures that moved: none" | |
| a593ff | cannot tell | cannot tell | tenor bar 1 beat 4, G#4 to D#4 | all measures inside the band | |
| bd7a56 | cannot tell | cannot tell | alto bar 7 beat 3 | "measures that moved: none" | |
| 9dc844 | cannot tell | cannot tell | bass bar 8 beat 3, B2 to G#2 (looks like the last chord) | "measures that moved: none" | |
| bbb786 | cannot tell | cannot tell | bass and tenor bar 14 beat 3 (looks like the last chord) | no line | |
| cb088d | cannot tell | cannot tell | alto and bass bar 11 beat 1 (looks like the last chord) | no line | |

## Counts

Same 6. Changed 40: a direction from me in 27 (a better 18, b better 8, gains and loses 1),
neither 3, cannot tell 10. The tool column gives a direction in 31, and I overrule it in 5
(two displaced bars and three voice exchanges).
