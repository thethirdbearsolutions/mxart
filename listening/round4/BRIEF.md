# Brief: one folk tune set in four parts, four ways

You are given a short traditional melody as an mxart file (`TUNE`). Write FOUR settings of it for
four voices, each as a complete `.mx` file. The format is described in /home/user/mxart-repo/README.md
(read the "Format" section). Tool: `python3 /home/user/mxart-repo/mxart.py check FILE` must print ok
for each file, and `python3 /home/user/mxart-repo/mxart.py lint FILE` lets you see what you wrote.

Common to all four files:
- Keep the header lines of the tune file exactly (tempo, time, grid). Add `@voices soprano alto tenor bass`
  before the first track. Four tracks named soprano, alto, tenor, bass, in that order, each
  `program=19 vel=90`. Same number of bars as the tune. Every voice sings from the first beat.
- The given melody must appear note for note, unchanged in rhythm.
- Sensible vocal ranges: soprano C4..G5, alto G3..D5, tenor C3..G4, bass E2..D4.
- Do not write comments in the files that name the style.

The four settings (file names exactly as given):

1. `bach.mx` — in the manner of a J. S. Bach chorale harmonisation. Melody in the soprano. Full
   triads with the third present on nearly every beat. No parallel fifths or octaves between any two
   voices. Alto, tenor and bass are lines in their own right: about a quarter of their notes should
   fall off the beat, as passing and neighbour notes in eighths. A purposeful bass. Proper cadences
   at the phrase ends; a suspension or two is welcome.

2. `hymn.mx` — in the manner of a plain nineteenth-century congregational hymnal. Melody in the
   soprano. Block chords, one per melody note or per beat; inner voices move as little as possible
   and may repeat a note for a long time. Full triads, simple primary harmony, no parallel fifths or
   octaves. Almost nothing off the beat in the lower voices.

3. `shape.mx` — in the manner of the Sacred Harp / Southern Harmony shape-note tradition. The melody
   goes in the TENOR (an octave lower than given if needed to fit the range); the soprano ("treble")
   sings its own independent tune above it, the alto and bass likewise each a singable tune. Harmony
   is built from open fifths, fourths and octaves; chords without a third are normal and the final
   chord has no third. Parallel fifths and octaves between voices are idiomatic and should occur
   freely. Voices may cross. No chromatic leading notes: stay in the scale of the tune. Mostly one
   note per beat in all parts.

4. `open.mx` — melody in the SOPRANO as in 1 and 2, but harmonised with the shape-note sound of 3:
   open fifths and octaves, many chords without a third, parallel fifths and octaves used freely,
   no chromatic notes, final chord without a third. Mostly one note per beat in the lower parts.

Write the four files into the output directory you are told, run `check` on each until all four
print ok, and finish by replying with one line per file: its name and the lint's count of
W_PARALLEL_5TH and W_PARALLEL_8VE warnings. Do not write anything else to disk.
