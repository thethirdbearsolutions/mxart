# sacred — devotional and sacred music in parts (reference corpus, MIDI)

Human-written sacred vocal music, converted from symbolic sources to MIDI, one file per hymn / chorale / mass
section / chant. Built by `fetch.sh` (scripts in `_work/scripts/`). `manifest.json` has one object per MIDI file with
the brief's fields plus `n_parts` (voice tracks with notes), `part_names`, `has_text` (text underlay present in the
source encoding) and `loads` (result of `mxart.load_any`).

## Counts

```
subset                  files  4part   text noload
chant                     402      0    402      0
chorales                  409    365    338      1
hymns                    1034    975    346      0
hymns_twostaff            528      1    507      0
monteverdi_secular         49      0     47      0
renaissance              2308   1187    304      3
renaissance_secular       407    142    112      1
shapenote                2078   1848      6      1
shapenote_modern           51      0     51      0
TOTAL                    7266   4518   2113      6
midi on disk not in manifest: 0 ; manifest entries without file: 0
```

By source within subsets:

| subset | collection | files | exactly 4 parts | text underlay |
|---|---|---|---|---|
| `chant` | GregoBase | 402 | 0 | 402 |
| `chorales` | Bach chorales (music21) | 409 | 365 | 338 |
| `hymns` | Open Hymnal | 346 | 330 | 346 |
| `hymns` | freehymns.org | 688 | 645 | 0 |
| `hymns_twostaff` | AlanWMueller/hymns | 35 | 1 | 35 |
| `hymns_twostaff` | English-Hymns (LilyPond MIDI) | 493 | 0 | 472 |
| `monteverdi_secular` | Monteverdi (music21) | 49 | 0 | 47 |
| `renaissance` | Josquin Research Project | 990 | 689 | 304 |
| `renaissance` | Palestrina (music21) | 1318 | 498 | 0 |
| `renaissance_secular` | Josquin Research Project | 407 | 142 | 112 |
| `shapenote` | shapenote.net: Harmonia Sacra | 53 | 46 | 0 |
| `shapenote` | shapenote.net: The Christian Harmony | 3 | 2 | 0 |
| `shapenote` | shapenote.net: The Christian Harmony (Alabama) | 131 | 131 | 0 |
| `shapenote` | shapenote.net: The Christian Harmony (Carolina) | 119 | 119 | 0 |
| `shapenote` | shapenote.net: The New Harp of Columbia | 40 | 39 | 0 |
| `shapenote` | shapenote.net: The Sacred Harp, 1991 Denson edition | 688 | 653 | 0 |
| `shapenote` | shapenote.net: The Sacred Harp, 2025 edition (new tunes) | 28 | 24 | 0 |
| `shapenote` | shapenote.net: The Sacred Harp, Cooper edition | 616 | 615 | 0 |
| `shapenote` | shapenote.net: The Sacred Harp, J. L. White edition (1911) | 42 | 16 | 0 |
| `shapenote` | shapenote.net: The Southern Harmony (W. Walker, 1835/1854) | 95 | 22 | 0 |
| `shapenote` | shapenote.net: West Gallery | 18 | 17 | 0 |
| `shapenote` | shapenote.net: carols | 31 | 30 | 0 |
| `shapenote` | shapenote.net: miscellaneous shape-note | 186 | 107 | 0 |
| `shapenote` | shapenote.net: new shape-note compositions | 28 | 27 | 6 |
| `shapenote_modern` | edjw/shapenote-compositions | 51 | 0 | 51 |

**Files with exactly four parts: 4518 of 7266.** Voice-count distribution over all files: 1 parts: 427, 2 parts: 587, 3 parts: 600, 4 parts: 4518, 5 parts: 692, 6 parts: 351, 7 parts: 16, 8 parts: 61, 9 parts: 2, 10 parts: 1, 12 parts: 7, 14 parts: 1, 15 parts: 1, 16 parts: 1, 24 parts: 1.

"4part" = exactly four note-bearing tracks. "text" = the source encoding carried text underlay (the MIDI itself only
carries lyrics where the converter wrote them: music21 and abc2midi write lyric events; Palestrina and nearly all shapenote files have none).

## Subsets and sources

| subset | what | source | format -> converter | licence |
|---|---|---|---|---|
| `hymns` | SATB congregational hymns, 4 voice tracks named Soprano/Alto/Tenor/Bass | **Open Hymnal Project** `https://openhymnal.org/OpenHymnal2026.11-abc.zip` (346 files, all converted) | ABC -> abc2midi 4.88 (`-NGUI`), score played once (the site's own MIDI repeats every verse, so it was not used) | "copyright: public domain" in 325 files; 21 files carry a notice for the words or setting (mostly "may be freely reproduced" terms) which is quoted verbatim in the manifest `licence` |
| `hymns` | hymn and gospel-song tunes, SATB | **freehymns.org** `https://github.com/freehymns/hymns` (`music/*/*.abc`, 689 files, 688 converted) | ABC (machine-converted from NoteWorthy Composer files of The Cyber Hymnal) -> abc2midi | `Z:Terms:Public Domain` in 605 converted files; 83 have no terms or say "no record of renewal" etc. -> marked unclear |
| `hymns_twostaff` | hymns with SATB **merged on two staves** (2 tracks: S+A, T+B) | `https://github.com/magdalenesacredmusic/English-Hymns` (LilyPond-built `.mid/.midi` shipped in the repo; 493 kept: one per hymn, `-Hymnal`/`-Melody` layout variants and name collisions dropped) | ly-midi, copied | music "believed to be in the public domain in the United States"; LilyPond source CC BY-NC 4.0 |
| `hymns_twostaff` | 35 hymn/gospel MusicXML files, mostly keyboard two-staff | `https://github.com/AlanWMueller/hymns` | mxl -> music21 | unclear (no licence) |
| `shapenote` | shape-note tunebooks: Sacred Harp 1991 (Denson), Cooper, J. L. White, Southern Harmony, Christian Harmony, Harmonia Sacra, New Harp of Columbia, West Gallery, misc. | `https://shapenote.net/music.htm` (Berkley Moore et al. transcriptions, one `.mxl` per tune; 2136 listed, 58 returned HTTP 404) | mxl -> music21 (after removing `<transpose>` elements, see below) | not stated on the site; per-book judgement in manifest (Southern Harmony / J. L. White: public-domain books; 1991 Denson and Cooper editions mix PD tunes with 20th-century ones -> "unclear"; `sh2025` and `new` sections -> "copyrighted") |
| `shapenote_modern` | 51 contemporary Sacred-Harp-style compositions | `https://github.com/edjw/shapenote-compositions` (LilyPond-built MIDI) | ly-midi, copied | copyrighted (no licence) |
| `chorales` | all Bach chorales in music21's corpus (`bach/bwv*.mxl|xml`), BWV number in `bwv` and in the file name | music21 corpus | mxl -> music21 | music PD; encoding ships with music21 (BSD-3) |
| `renaissance` | Palestrina mass sections (all 1318 kern files) | music21 corpus `palestrina/` | kern -> music21 | music PD; ships with music21 |
| `renaissance` / `renaissance_secular` | Josquin Research Project: Josquin, La Rue, Ockeghem, Martini, Gaspar, Busnoys, Du Fay, Obrecht, Compere, Japart, Agricola, Isaac, anonymous ... (masses per movement, motets; chansons and other secular pieces go to `renaissance_secular` by the `AGN` genre record) | `https://github.com/josquin-research-project/jrp-scores` (1397 kern files) | kern -> music21 | CC BY-NC 4.0 (encodings); music PD |
| `monteverdi_secular` | Monteverdi madrigals, books 3-5 (49 mxl) | music21 corpus `monteverdi/` | mxl -> music21 | music PD; ships with music21 |
| `chant` | 402 Gregorian chants, stratified by office part (antiphons, hymns, responsories, propers ...) | `https://github.com/gregorio-project/GregoBase` (`gregobase_online.sql`, 20 875 chants; only rows flagged not-copyrighted and not duplicates) | gabc -> own minimal reader (`_work/scripts/gabcconv.py`) | unclear (melodies PD; GregoBase rows flagged non-copyrighted; no dataset licence) |

## Conversion notes and caveats

- **Part names**: Open Hymnal / freehymns voices are named Soprano/Alto/Tenor/Bass when the ABC layout is the standard
  `(S1V1 S1V2) | (S2V1 S2V2)` or `(1 2) (3 4)`; otherwise `Voice <id>`. Palestrina and JRP names come from the kern
  (`Cantus/Altus/Tenor/Bassus`, `Superius/...`). Bach, Monteverdi and shapenote names come from the MusicXML.
- **Open Hymnal non-4-part files** (16 of 346) are melody+accompaniment or descant layouts; `note` gives the layout.
- **freehymns**: the `w:` lines hold syllable placeholders (A1, A2 ...); the real texts are separate `.txt` files, so
  `has_text` is false. Titles are tune names. Many of these tunes are also in Open Hymnal in a different encoding
  (not deduplicated). abc2midi reported errors for 24 files (13 Open Hymnal, 11 freehymns; count in `note`); `Ayrton.abc` (freehymns) has no `X:` field and produced no MIDI.
- **hymns_twostaff**: four voices exist musically but share two tracks/channels, so they cannot be split by track.
  Rebuilding from the LilyPond source with one staff per voice would need LilyPond plus edits to every file; skipped.
- **shapenote**: every part in these MusicXML exports (bass included) carries `<transpose><octave-change>-1` with no
  `<diatonic>`, which music21 10.5 cannot parse (TypeError). The element is removed before parsing, so MIDI is at
  written pitch (tenor and treble are sung in both octaves anyway). No text underlay in any of these files.
  Three-part tunes (treble/tenor/bass, no alto) are common in the older books. `composer` is the attribution line
  from the transcription, which is sometimes a source tunebook rather than a person.
- **shapenote_modern**: LilyPond MIDI has extra `treble-low` / `tenor-low` tracks (octave doublings), hence 5-6 tracks.
- **chorales**: `bwv846` (WTC prelude, not a chorale) and three `.krn` duplicates of `.mxl` files were left out, giving
  409 files. Files with more than 4 parts are chorales with obbligato instruments (e.g. `bwv248.64-6`, 14 parts).
  Overlap with the 36 chorales already in `/home/user/mxbench/human/chorale` was not removed; match on `bwv`.
- **Palestrina**: the corpus splits long movements into sections (`Credo_63_a`, `_b` ...): one file per section.
  No text underlay in the source. `year` is null for all Renaissance items (composer dates are in `note` for JRP).
- **JRP**: 416 of 1397 kern files have a `**text` spine. Repeats/sections are written straight through as music21 reads them.
- **chant**: monophonic. gabc has no measured rhythm: every note is written as an eighth, a note with a punctum mora
  (`.`) as a quarter, episema (`_`) as a dotted eighth, divisiones as rests. Flats are applied from an `x` sign to the end
  of the syllable group only (gabc scope is the word/bar, so a few B flats may be missing). Liquescents, quilismas
  etc. are plain notes. Syllables are written as MIDI lyric events. This is a pitch-sequence corpus, not a rhythmic one.
- `year` is the tune/setting year parsed from the source credit line where one exists (hymns, some shapenote); else null.

## Looked for and not got

- **Sacred Harp / Southern Harmony in kern or ABC**: none found on GitHub (searches: "sacred harp", "shapenote",
  "shape note", "southern harmony", "hymnal kern", "humdrum hymns"). The Sacred Harp GitHub repos are metadata/minutes only.
  shapenote.net MusicXML was the only note-level source found.
- **Spirituals / gospel as a separate set** (`spirituals_gospel`): no clearly public-domain symbolic corpus found (web
  search turned up scans and recording metadata only). Not created. Gospel songs (Doane, Sweney, Bliss, etc.) are
  present inside `hymns` (freehymns, Open Hymnal) but are not separated out.
- **music21's 8 Josquin `.abc` files**: skipped; they parse to a single voice per score and JRP covers the works.
- **CantusCorpus (volpiano chant)** `https://github.com/bacor/cantuscorpus`: seen, not fetched (GregoBase was enough;
  Cantus data is CC BY-NC-SA).
- **kenakofer/hymnsinger** (1.7 GB LilyPond repo), **kulp/eog** (Echoes of Grace, LilyPond), **karlinhigh/mennonite-hymns**:
  LilyPond sources without prebuilt MIDI; LilyPond was not installed for them.
- `bdumont/Open-Hymnal` on GitHub is an empty repository; the website zip is the source.
- `gh api` could not be used for repo trees (GitHub API access is limited to session repos); plain `git clone` worked.

## Validation

Every MIDI was loaded with `mxart.load_any` (in-process, same call as the brief's one-liner); result in `loads`.
6 of 7266 files return a falsy result (`None`, no exception) and are kept:

- `midi/chorales/bwv248.64-6.mid` (14 parts)
- `midi/renaissance/jrp_Duf2027a-Ave_maris_stella_verse_2__Sumens_illud_ave-chant.mid` (1 parts)
- `midi/renaissance/jrp_Jos1710-Laudate_dominum_omnes_gentes.mid` (16 parts)
- `midi/renaissance/jrp_Jos1808-Qui_habitat_in_adjutorio_altissimi.mid` (24 parts)
- `midi/renaissance_secular/jrp_Duf3069-Resvelons_nous_resvelons_amoureux__Alons_en_bien_tos_au_may.mid` (3 parts)
- `midi/shapenote/cooper_C_511b.mid` (4 parts)

Conversion failures (no MIDI written): 1 (`freehymns music/a/Ayrton.abc`, no `X:` field). 58 shapenote.net links were HTTP 404.

