# dance — courtly and social dances, c.1508–1740

1245 MIDI files, one dance (or one suite movement) per file. `python3 fetch.py` rebuilds everything
(downloads are cached in `_work/`, 284 MB; a cold run takes roughly 15 minutes at <= 2 requests/s per host).
`manifest.json` has one object per file; `genre` is the normalised dance type, `subset` is the source collection.
Validation with `mxart.load_any`: 1244 load, 1 fails (`midi/mutopia/mutopia741_Bach.mid`, Bach's organ Passacaglia BWV 582).

## Counts per subset

| subset | files | what | source format | licence |
|---|---|---|---|---|
| playford_dancing_master | 532 | Playford, *The Dancing Master* vol. 1, tunes 1–535 of the 1651–1709 editions, melody only | ABC -> music21 | unclear (no statement; tunes PD) |
| dcmlab_bach_en_fr_suites | 81 | Bach English + French suites BWV 806–817, dance movements and their doubles | DCML notes.tsv -> MIDI | CC BY-NC-SA 4.0 |
| dcmlab_bach_solo | 54 | Bach solo violin partitas, cello suites, flute partita (dance movements; incomplete for BWV 1004–1006) | DCML notes.tsv -> MIDI | CC BY-NC-SA 4.0 |
| dcmlab_couperin_concerts | 43 | F. Couperin, Concerts royaux / Les goûts-réünis, dance movements | DCML notes.tsv -> MIDI | CC BY-NC-SA 4.0 |
| dcmlab_couperin_clavecin | 1 | Couperin, L'art de toucher le clavecin: the allemande | DCML notes.tsv -> MIDI | CC BY-NC-SA 4.0 |
| mutopia | 73 | Bach partitas BWV 825–830 (part), BWV 1004/1006/1006a/997 movements, Anna Magdalena minuets/polonaises, Handel Aylesford pieces, Froberger suite, Arbeau, Milán, etc. | LilyPond-built MIDI | per file: Public Domain 52, CC BY-SA 3.0 15, CC BY-SA 4.0 5, CC BY 4.0 1 |
| gerbode_attaingnant_1530 | 61 | Attaingnant, *Dixhuit basses dances* (1530): basse dances, branles, pavanes, gaillardes | MIDI from lute tablature | unclear |
| gerbode_dowland | 59 | John Dowland lute solos: pavans, galliards, almains, jigs, corantos, Lachrimae | same | unclear |
| gerbode_holborne | 50 | Anthony Holborne pavans, galliards, almains | same | unclear |
| gerbode_ballard_1614 / _1611 | 36 / 29 | Robert Ballard lute books: ballets, courantes, voltes, branles | same | unclear |
| gerbode_varietie_1610 | 31 | R. Dowland, *Varietie of Lute-Lessons*: pavins, galliards, almains, corantos, voltes | same | unclear |
| gerbode_adriaenssen_1584 | 30 | Adriaenssen, *Pratum musicum*: passamezzi, galliards, allemandes, branles | same | unclear |
| gerbode_molinaro_1599 | 30 | Molinaro: saltarelli, passamezzi, galliards | same | unclear |
| gerbode_leroy_1568 | 28 | Le Roy: branles, pavanes, gaillardes, passemezes | same | unclear |
| gerbode_dalza_1508 | 22 | Dalza (Petrucci 1508): pavane alla venetiana/ferrarese, saltarelli, pive, calate | same | unclear |
| gerbode_robinson_1603, _negri_1604, _barley_1596 | 11 / 8 / 6 | Robinson *Schoole of Musicke*, Negri *Nuove inventioni di balli*, Barley | same | unclear |
| gerbode_misc_composers | 60 | composer folders with fewer than 10 dances each (Byrd, Susato, R. Johnson, Morlaye, Borrono, Caroso, Gallot, Froberger, de Visée ...) | same | unclear |

## Counts per dance type (`genre`)

country_dance 532, galliard 123, courante 87, pavane 84, allemande 78, sarabande 46, branle 46, gigue 40,
minuet 36, other:ballet 26, gavotte 21, other:basse_danse 18, bourree 17, other:passamezzo 17, other:calata 12,
other:saltarello 11, other:volta 11, chaconne 5, other:passacaglia 5, other:polonaise 5, other:passepied 4,
other:loure 4, other:musette 4, other:siciliana 3, other:spagnoletta 2, other:pavaniglia 2, and one each of
other:rigaudon, forlane, tambourin, canarie, moresca, tanz.

Spelling variants are folded (pavan/pavin/paduana -> pavane; almain/alman/allemanda -> allemande;
coranto/corrente -> courante; jig/giga/gique -> gigue; brando/bransle -> branle; Menuett/Minuetto -> minuet).
Passacaglia is kept apart from chaconne as `other:passacaglia`. Everything in Playford is `country_dance`
even when the tune title names another dance (noted per file).

## How each source was handled

- **DCMLab** (`github.com/DCMLab/{bach_en_fr_suites,bach_solo,couperin_concerts,couperin_clavecin}`): scores are
  MuseScore `.mscx`, which music21 cannot read and MuseScore is not installed. The repos also ship `notes/*.tsv`
  (every note with exact score onset, duration, MIDI pitch, staff, tie flag), so `fetch.py` writes MIDI directly from
  those: one track per staff, ties merged, time signatures kept. Limits: repeats are not unfolded, first and second
  endings play in sequence, grace notes and ornaments are absent, tempo is a fixed 96. Preludes, airs, fugues and
  other non-dance movements are left out; a "Double" or "Trio" takes the genre of the dance it belongs to.
- **Mutopia**: the listing pages for Style=Renaissance and Style=Baroque (734 pieces) were read and titles matched
  against dance names. Single `.mid` downloads are used as they are; for `-mids.zip` only members named after a dance
  are kept. Seven zips have members that are only numbered (Bach partitas 825, 826, 827, 828, 829, 830; Froberger
  Suite VII): movements were assigned by position and time signature and each such file says so in `note`. Bach
  movements already present from DCMLab are skipped (same BWV and dance type), as are modern arrangements
  (guitar, saxophone, trombone, string quartet, transpositions).
- **Playford**: 536 single-tune ABC files `*_PLFD<year>_<nnn>.abc` from John Chambers' collection
  (`trillian.mit.edu/~jc/music/book/Playford/`), converted with music21. `year` is the edition where the tune first
  appears. 15 files needed their repeats flattened because music21 could not expand them; 4 failed outright
  (CountryAbigail 240, GloryOfTheSun 142, HangSorrow 486, SanchoPancho 342).
- **Gerbode lute editions** (`browse.lutemusic.org`): MIDI files exported from Sarge Gerbode's Fronimo tablature
  editions. These are score-derived, not performances (single track, 384 ticks per quarter, onsets on the grid).
  File names were matched against dance names; where the site has several encodings of one piece (other tuning,
  7/8/9-course versions) only one is kept. `composer` for source-book subsets is the book's author/publisher;
  individual attributions, where known, are in the file name/title. `year` for composer-folder files is an
  approximate active date and flagged in `note`.

## Pairing

61 files carry a pairing in `note`: Menuet/Bourrée/Gavotte/Courante I–II pairs in the Bach suites (30), and
pavan–galliard pairs sharing a name within a lute folder (31, mostly Attaingnant 1530). Many more pavan–galliard
pairs exist in Holborne, Dowland and Varietie but are not linked, because the source file names do not share a name.
Dalza's pavana–saltarello–piva groups are not linked either.

## Looked for and not got

- **Susato, Danserye (1551)** and **Praetorius, Terpsichore (1612)** as collections: no symbolic source found.
  Only one Susato piece (battle pavane, lute arrangement) came through lutemusic.org; the Praetorius folder there
  holds no MIDI dances.
- **Fitzwilliam Virginal Book** pavans and galliards, **Gervaise**, **Purcell**, **Rameau/Couperin harpsichord
  suites**: not on Mutopia beyond single items; no GitHub source located. Byrd is represented by one lute pavan.
- **Dowland's Lachrimae (1604) consort pavans**: not found; the lute Lachrimae pavan and galliard are included
  (three encodings: Dowland folder in G, Barley 1596, galliard to Lachrimae).
- **KernScores**: `kern.humdrum.org` returned 503; the GitHub mirrors listed by `humdrum-tools/humdrum-data` hold no
  dance repertoire, and `hleveillegauvin/KernScores` holds only 60 unrelated files.
- **music21 corpus**: no suites or period dances (the Bach folder is chorales; trecento is too early; airdsAirs,
  ryansMammoth and oneills1850 are later fiddle repertoire).
- **DCMLab/handel_keyboard**: only the "Harmonious Blacksmith" air and variations, nothing taken.
- **Mutopia**: Lully ballets (LWV 5, 8, 22, 43), Royer's *Pièces de clavecin*, Boismortier, Handel and Telemann
  sonatas have numbered zip members with no movement titles and were not taken; Bach cello suites and French suites
  there were skipped as duplicates of DCMLab. Mutopia's Renaissance section is 57 pieces, nearly all vocal.
- **Ceolas Playford.abc** (81 tunes, 1651 edition) was downloaded to `_work/playford/` but not converted: it
  duplicates the trillian set.
- abcnotation.com returned 503, cpdl.org 403; abc2midi, LilyPond and MuseScore are not installed and were not added.

## Licence caveats

- DCMLab: CC BY-NC-SA 4.0 (non-commercial, share-alike) applies to their data; the MIDI here is derived from it.
- Mutopia: licence is per piece and recorded per file.
- Playford ABC and the Gerbode lute MIDI: no licence statement was found, so both are marked `unclear` (993 files,
  80% of the set). The music is public domain; the transcriptions/editions are modern.
