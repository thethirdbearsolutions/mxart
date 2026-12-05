# folk — traditional melodies (reference corpus, human-written)

13,988 MIDI files, one tune per file, in `midi/<subset>/`. `manifest.json` has one object per file
(brief's fields plus `loads`, `collection`, `region`, `metre`, `key`). Rebuild with `./fetch.sh`
(helpers in `scripts/`; scratch, clones and logs in `_work/`).

## Counts

| subset | files | load in mxart | what |
|---|---|---|---|
| `shanties` | 260 | 259 | sea shanties and sailors' songs |
| `fiddle` | 3,506 | 3,506 | dance tunes: reels, jigs, hornpipes, strathspeys, marches, waltzes, morris |
| `airs` | 1,783 | 1,779 | slow airs, song airs and untyped 18th/19th-c. tunes from the same tune books |
| `song` | 8,426 | 8,424 | folk songs (Essen Folksong Collection) |
| `carols` | 13 | 13 | Christmas carols (Nottingham database `xmas` file) |
| total | 13,988 | 13,981 | 7 files fail `mxart.load_any` (kept, `"loads": false`) |

Not converted (11 tunes, listed in `_work/failures.json`): 4 time out in music21 (>40 s: O'Neill 708, 866, 1000;
Northumbrian Minstrelsy 71), 6 give "no notes" (4 two-voice American fife tunes, 2 Aird), 1 ABC parse error.
387 duplicates removed (same title and same first 20 notes within a subset; O'Neill's overlapping
files in the music21 corpus and the repeated copies in the John Chambers mirror account for most).

### shanties (260)

| collection | files | format | licence |
|---|---|---|---|
| R. R. Terry, *The Shanty Book, Part I* (1921), Project Gutenberg #20774 | 30 | MIDI (voice + piano tracks), made from the edition by PG transcribers | public domain |
| Digital Tradition (Mudcat) tunes as ABC, `yetist/music-score` `abc/abc_dtrad` | 93 | ABC, melody | unclear |
| folkinfo.org song database, mirror in `syntithenai/abc2book` `abcresources/folkinfo` | 44 | ABC, melody | unclear |
| John Chambers' ABC collection, mirror in `syntithenai/abc2book` `abcresources/jc*`, `misc` | 70 | ABC, melody | unclear |
| `brewingcode/shanties` songbook | 23 | ABC, melody + chord track | unclear; 8 are modern copyrighted songs, marked |

Genre split (manifest `genre`): 167 work shanties (Terry's carry the working type: windlass/capstan, halliard,
fore-sheet, bunt), 85 "sea song / forebitter", 8 "modern shanty-style song" (Barrett's Privateers, The Last
Shanty, Bosun Bill, Joli Rouge ... composer and `copyrighted` set in the manifest).
The ABC shanties were picked from the mirrors by title/header keyword (`scripts/shanty_select.py`:
about 150 known shanty titles plus "shanty/chantey/capstan/halyard/Hugill/sea song" in the header) and are
**not hand-verified**; the shanty vs. sea-song label is also a keyword rule. The same song usually appears
in several versions (different collectors/keys), which the title+notes de-duplication keeps on purpose.

### fiddle (3,506) and airs (1,783)

| collection | fiddle | airs | source |
|---|---|---|---|
| O'Neill's *Music of Ireland* (1850 melodies, 1903) | 1,205 | 699 | music21 corpus `oneills1850` |
| Ryan's Mammoth Collection (Boston 1883) | 1,045 | – | music21 corpus `ryansMammoth` |
| Nottingham Music Database (cleaned) | 1,006 | – (+13 carols) | `jukedeck/nottingham-dataset` MIDI |
| Aird's Airs, books 1–6 (Glasgow 1778–1801) | 246 | 931 | music21 corpus `airdsAirs` |
| Northumbrian Minstrelsy (1882) | 2 | 126 | music21 corpus `miscFolk` |
| Colonial and Civil War American fife music | 2 | 27 | music21 corpus `miscFolk` |

Tune types in `fiddle`: reel 1,313, jig 597 + double jig 426 + slip jig 90, hornpipe 590, strathspey 92,
march ~140, waltz 54, clog 37, morris 31, plus small numbers of rants, flings, country dances.
Type comes from the ABC `R:` field or a type word in the title; O'Neill's has neither, so its type is set
from the book's section number ranges (1–625 airs, 626–700 Carolan, 701–1115 double jigs, 1116–1175 slip
jigs, 1176–1550 reels, 1551–1775 hornpipes, 1776–1800 long dances, 1801–1850 marches/misc; approximate at
the boundaries). Anything in Aird / Northumbrian / fife without a recognisable type went to `airs` as
"air / untyped tune" — that group certainly contains dance tunes too.
Nottingham files have two tracks, `Melody` and `Chords` (the repo's own MIDI, track names added);
its `reels*` files also hold polkas and marches in 2/4 and 4/4.

### song (8,426)

All 31 Essen ABC files in the music21 corpus (8,514 tunes, 88 duplicates removed). `region` is the ABC `O:`
field: about 6,800 German-speaking Europe (incl. Lothringen 561, Luxemburg 613, Alsace, Switzerland, Austria),
1,226 China (`han1`, `han2`, some others), small groups from Ireland, the Netherlands, eastern and south-eastern
Europe, a handful from the Americas and Asia. So "several countries" is true but lopsided: it is a German
collection with a Chinese block. Essen's own genre field is kept in `note` ("R: Ballade, Liebe ...").
The 34 Essen songs already in /home/user/mxbench/human will overlap with this subset.

## Conversion

- ABC → MIDI with music21 10.5 (`scripts/abc2mid.py`), one tune per file. abc2midi is not installed
  (no apt/pip package reachable) and was not built.
- Repeats are expanded where music21 could do it; 128 files have `"repeats NOT expanded"` in `note`
  (bars as written, so first and second endings play one after the other).
- Grace notes dropped; lyrics (`w:`) dropped. Chord symbols, where the ABC has them, are realised as block
  chords on a separate `Chords` track (brewingcode shanties; Nottingham has its own chord track).
- No tempo is implied by the sources: music21's default 120 bpm unless the ABC has `Q:`.
- Everything is score-derived and quantised; there is no performance MIDI in the set.

## Looked for and NOT obtained

- **The Session (`adactio/TheSession-data`) — deliberately not used.** Its LICENSE.md forbids processing the
  material "in any way with Large Language Models ... utilizing LLM tools". The clone was deleted unprocessed
  and the copy inside the `abc2book` mirror is removed by `fetch.sh` before anything reads it. A person
  could still take it with a plain script if they judge that the licence allows their use.
- Cecil Sharp, *English Folk-Chanteys* (1914): no ABC/MusicXML edition found (Wikisource 404, IMSLP is scans
  only); individual Sharp versions may be among the folkinfo/JC files but are not labelled as such here.
- Stan Hugill, *Shanties from the Seven Seas*: in copyright; only the few tunes others transcribed (via folkinfo).
- abcnotation.com: 503 on both attempts. mudcat.org: 503. trillian.mit.edu tune finder (CGI): timed out
  (its content was reached through the `abc2book` mirror instead).
- contemplator.com sea songs (~165 pages): now serves audio (`.mid.ogg` / `.mp3`) only, the `.mid` files 404.
- folktunefinder.com, tunearch.org, musescore.com, cpdl.org: 403 through the proxy.
- `wingerjc/ChanteySongs`: index of titles/collections in XML, no notation.
- Other Project Gutenberg shanty books: none found besides Terry Part I.
- Left unused in the `abc2book` mirror (already plenty of dance tunes): Henrik Norbeck's ABC tunes (3,473),
  folktunefinder (102k), Robinson (13k), the rest of the John Chambers index (61k). Good next source for more
  fiddle tunes or songs, licence unclear throughout.

## Licence caveats

- Public domain as editions: Terry 1921, O'Neill 1903, Ryan 1883, Aird 1778–1801, Northumbrian Minstrelsy 1882.
  The ABC transcriptions (John Chambers, Jack Campin and others) carry no explicit licence; they are redistributed
  by music21 (BSD) without a licence statement of their own. Manifest says "public domain (... edition); ABC
  transcription ... no stated licence".
- Essen: "unclear" — music21's note says non-commercial distribution was permitted by the project owner.
- Nottingham: the jukedeck repo is GPL-3.0; the underlying database (Eric Foxley) has no clear licence.
- Digital Tradition, folkinfo, John Chambers mirror, brewingcode: "unclear" (traditional tunes, unlicensed
  transcriptions; the hosting repos are MIT / unlicensed but do not own the content).
- 8 brewingcode items are modern compositions: "copyrighted".
