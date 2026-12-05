# chamber — Baroque / Classical chamber works and concerti (symbolic, one MIDI per movement)

Built by `fetch.sh` (clones + downloads) and `build.py` (conversion with music21 10.5.2 + mido, validation with
`mxart.load_any`, manifest). Helper scripts: `fetch_mutopia.py`, `fetch_tobis.py`, `readme_stats.py`; `pdmx_selection.json` is the
hand-picked PDMX file list. Scratch (source clones, downloads, `results.json`, `failed_conversions.json`) is in `_work/`.

## Groups (by subset name)

- **main** (no prefix): composers up to and including the generation before Beethoven. NO symphonies.
- **`chopin`**: Chopin (explicitly allowed): 24 preludes + mazurkas (kern), plus any Chopin chamber item Mutopia had.
- **`negative_*`**: Beethoven and post-Beethoven Romantic quartets, kept ONLY as negative examples (a moderate amount).
- **`modern_*`**: Debussy / Satie / Ravel / Vaughan Williams generation.
- **`solo_keyboard`** (main group, kept modest and capped per source): solo keyboard sonatas/suites, not chamber.

Manifest fields: `file, subset, composer, composer_born, title, work, movement, year` (publication year of the opus where known,
else null), `genre` (trio_sonata | solo_sonata | quartet | quintet | other_chamber | concerto_grosso | solo_concerto | solo_keyboard),
`instrumentation, source, source_format, licence, loads` (mxart.load_any result), `tracks, notes, note`.

## Sources that worked

| source | what | format | licence |
|---|---|---|---|
| github.com/musedata/humdrum-haydn-quartets, humdrum-mozart-quartets | Haydn quartets (210 mvts), Mozart quartets (82 mvts) | kern | CCARH MuseData licence: copyright CCARH, restricted — treat as copyrighted |
| github.com/musedata/humdrum-corelli | Corelli op. 5 violin sonatas, op. 6 concerti grossi (opp. 1/3/4 trio sonatas NOT re-converted: already in mxbench/human from DCMLab) | kern (pitch+duration only) | CCARH |
| github.com/musedata/vivaldi | Vivaldi op. 1 trio sonatas, op. 2 violin sonatas | kern | CCARH |
| **bitbucket.org/musedata/{vivaldi,bach,handel,mozart}** (found via the control spreadsheet behind musedata.org) | Vivaldi concerti opp. 3, 4, 8, 9, 10, 12 (+ fragments of 7, 11, RV 444), op. 5 sonatas; Bach Brandenburg 1-6 + violin concerti BWV 1041/1043; Handel op. 2 + op. 5 trio sonatas, op. 3 + op. 6 concerti grossi, misc. concertos HWV 287-318, 334; Mozart piano concerti K.450/453/459/466/467, clarinet concerto K.622, duos K.423/424/487 | MuseData stage2 (Handel op. 6 and some HWV: stage1) via music21's musedata parser | CCARH |
| github.com/craigsapp/beethoven-string-quartets | Beethoven quartets (negative) | kern | CCARH-derived |
| github.com/craigsapp/bach-musical-offering, mozart-piano-sonatas, haydn-piano-sonatas, chopin-preludes, chopin-mazurkas | Musical Offering; solo keyboard; Chopin | kern | unclear (kernScores) |
| /home/user/openscore/stringquartets (OpenScore String Quartets) | only scores that ship an .mxl: Boccherini, Dittersdorf, Gossec, Hoffmeister, Saint-Georges, Viotti, Cherubini (main); Debussy, Ravel etc. (modern); Romantic composers capped at 4 movements each (negative). Haydn/Mozart/Beethoven from OpenScore skipped (covered by kern; Haydn + Saint-Georges already in mxbench/human) | MusicXML | CC0 |
| github.com/DCMLab/* | pleyel_quartets, couperin_concerts, bach_solo (unaccompanied vn/vc/fl), mendelssohn_quartets (negative, capped 16), keyboard corpora (capped), debussy_suite_bergamasque, ravel_piano | DCML note TSVs (own TSV->MIDI writer; MuseScore files not needed) | CC BY-NC-SA 4.0 |
| mutopiaproject.org | chamber/concerto pieces by ~45 allowed composers (Telemann, Quantz, Handel, Bach, Mozart, Haydn, Boismortier, Devienne, Rolla, the Gimo mandolin collection ...), Satie/Debussy/Holst for modern | LilyPond-built MIDI | per piece (PD / CC BY / CC BY-SA), recorded per file |
| tobis-notenarchiv.de | J.S. Bach chamber music BWV 1013-1040 (violin/flute/gamba sonatas, trio sonatas) | MIDI exported from capella; WHOLE WORK per file | CC BY-NC-SA 4.0 |
| Zenodo 15571083 (PDMX, MuseScore.com public-domain uploads) | hand-picked files for composers found nowhere else: Geminiani, Tartini, Locatelli, Leclair, Albinoni, Quantz, Stamitz, Boccherini, C.P.E. Bach, Telemann, Valentini; Vaughan Williams, Satie, Debussy, Ravel | MIDI (MuseScore export) | uploader-declared CC0 / PD mark; unverified user transcriptions |

## Wanted and NOT found (or not fetched)

- **Geminiani**: no edition-quality corpus exists in any source reached. Got only 6 small PDMX user transcriptions
  (Sonata II mvts 1, 2, 4 for 2 parts; a flute solo in F; two versions of "Geminiani's minuet"). No concerti grossi (opp. 2, 3, 7, or the Corelli arrangements).
  IMSLP does hold symbolic Geminiani files — Concerto grosso H.82 (.mid), Solo Sonata in E minor (4 .mid, ex-WIMA), six cello sonatas op. 5 (LilyPond zips) —
  but IMSLP file downloads sit behind a bot check (captcha) which was not circumvented. Not on Mutopia, not in MuseData, DCMLab, OpenScore, music21, kern repos.
- **Tartini, Locatelli, Leclair, Albinoni, Stamitz**: only a handful of PDMX user transcriptions each (see per-composer table). **Hummel** chamber, **Dittersdorf** beyond one OpenScore quartet, **J.C. Bach** chamber: nothing (J.C. Bach only as keyboard sonatas).
- **Telemann**: no MuseData/kern set located (not in the MuseData Bitbucket/GitHub repos); only Mutopia (8 pieces) + PDMX transcriptions.
- **Vaughan Williams**: no chamber corpus. Only PDMX user uploads: Six Studies in English Folk Song (cl+pf), Ten Blake Songs (voice+oboe), four Songs of Travel (voice+piano, not strictly chamber). Marked copyrighted (d. 1958).
- **kern.humdrum.org** returned 503 throughout (kern.ccarh.org / kernscores.stanford.edu unreachable), so nothing that exists only there was fetched.
- **Handel op. 6** is from MuseData *stage1* (no part names; pitch+duration). **Vivaldi opp. 6, 7, 11** are mostly absent from the Bitbucket repo as stage2 data.
- **Bach orchestral suites BWV 1066-69** and all symphonies (Mozart, Beethoven in MuseData) deliberately skipped. Mozart quartets in bitbucket `mozart/bhl/qrtets` skipped (same as kern).
- **OpenScore quartets without .mxl** (122 .mscx/.mscz-only scores) not converted: no MuseScore binary installed (heavy toolchain).
- **DCMLab/ABC** (Beethoven quartets) cloned but not converted: duplicate of the kern Beethoven set.
- **LilyPond sources** (IMSLP Geminiani cello sonatas; Mutopia .ly) not built: LilyPond not installed; Mutopia's own prebuilt MIDI used instead.
- music21's bundled corpus (haydn/mozart/beethoven quartet movements, corelli op3no1, cpebach) not used: all duplicates of the above.
- GitHub organisation listings/search are blocked in this session (API 403, HTML 403), so repositories had to be guessed by name; other musedata/craigsapp repos may exist.

## Caveats

- Tempo is a fixed 100 bpm in all converted files (source tempi not carried over). Repeats are not expanded. Grace notes are dropped.
- Anacrusis: converted files are left-padded so that barlines fall on full bars (same convention as mxbench/human).
- MuseData: only files in the "score" group are used (extra "sound"-only doublings dropped). Transposing instruments (horns in BWV 1046, trumpet in BWV 1047, clarinet in K.622, winds in Mozart concerti) may be at written, not sounding, pitch.
- kern from CCARH carries pitch and duration only; kern part names missing in some files -> "Violin 1/2, Viola, Violoncello" assumed for quartets (top-down order), else "part N".
- Mutopia: files are per piece as published; where a zip held per-movement and whole-work MIDIs the per-movement ones were kept; per-part MIDIs dropped by filename heuristics. Genre is guessed from title/instrumentation. A few vocal or arranged items may have slipped through.
- tobis and some PDMX/Mutopia files contain a whole multi-movement work in one MIDI (flagged in `note`).
- PDMX items are unverified MuseScore user transcriptions; some are arrangements. Licence is what the uploader declared.
- "Cherubini" is in the main group by birth year (1760) although his quartets date from 1814-37.
- Vivaldi op. 3 is labelled concerto_grosso as a set (concerti for 1, 2 and 4 violins).
- Files with `loads: false` are kept (tool limits are a finding); see counts below. Failed conversions are listed in `_work/failed_conversions.json`.

## Counts

Not everything planned was converted: the run was stopped at the time box (the machine was heavily shared), leaving 63 OpenScore Romantic
quartet movements (negative group, lowest priority) unconverted; `./fetch.sh` (or `python3 build.py .`) resumes them. 14 further sources failed to convert
(music21 parser errors: 7 MuseData movements incl. BWV 1043/i, 6 OpenScore modern quartets — Berg, Cras, Janáček 1+2, Zemlinsky 2+3 — and one timeout, Bridge no. 2);
all are listed in `_work/failed_conversions.json`. 27 files do not load in `mxart.load_any` (mostly large-ensemble concerto movements, esp. Mozart piano concerti: 14 of 18); they are kept and flagged `loads: false`.

Total MIDI files: 2048; loading in mxart: 2021; not loading: 27

Groups: main 1797, negative 89, chopin 76, modern 86

### Per subset
| subset | files | loads |
|---|---|---|
| mutopia_baroque_classical | 340 | 336 |
| solo_keyboard | 224 | 224 |
| haydn_quartets | 210 | 210 |
| vivaldi_concerti | 188 | 186 |
| handel_trio_sonatas | 104 | 104 |
| vivaldi_sonatas | 103 | 103 |
| bach_chamber | 102 | 102 |
| couperin_concerts | 91 | 91 |
| handel_concerti_grossi | 91 | 89 |
| mozart_quartets | 82 | 82 |
| chopin | 76 | 76 |
| negative_beethoven_quartets | 71 | 71 |
| corelli_concerti_grossi_op6 | 68 | 68 |
| pdmx_rare_composers | 52 | 51 |
| corelli_violin_sonatas_op5 | 49 | 49 |
| modern_pdmx | 29 | 28 |
| bach_concerti | 24 | 23 |
| modern_mutopia | 22 | 22 |
| handel_concerti_misc | 21 | 19 |
| mozart_concerti | 18 | 4 |
| negative_romantic_quartets | 18 | 18 |
| modern_vaughan_williams | 15 | 15 |
| openscore_quartets_classical | 15 | 15 |
| modern_quartets | 11 | 11 |
| modern_piano | 9 | 9 |
| mozart_chamber | 9 | 9 |
| pleyel_quartets | 6 | 6 |

### Per genre (all groups)
| genre | files | loads |
|---|---|---|
| quartet | 474 | 474 |
| solo_keyboard | 356 | 356 |
| solo_sonata | 325 | 325 |
| solo_concerto | 264 | 242 |
| other_chamber | 241 | 239 |
| concerto_grosso | 220 | 217 |
| trio_sonata | 162 | 162 |
| quintet | 6 | 6 |

### Per genre (main group only)
| genre | files | loads |
|---|---|---|
| quartet | 374 | 374 |
| solo_sonata | 325 | 325 |
| solo_concerto | 264 | 242 |
| solo_keyboard | 225 | 225 |
| other_chamber | 221 | 220 |
| concerto_grosso | 220 | 217 |
| trio_sonata | 162 | 162 |
| quintet | 6 | 6 |

### Per composer (main group)
| composer | files | loads |
|---|---|---|
| Vivaldi | 304 | 302 |
| Haydn | 266 | 266 |
| J.S. Bach | 259 | 258 |
| Handel | 238 | 234 |
| Mozart | 225 | 207 |
| Corelli | 118 | 118 |
| Couperin | 100 | 100 |
| Telemann | 39 | 39 |
| C.P.E. Bach | 34 | 34 |
| D. Scarlatti | 30 | 30 |
| J.C. Bach | 29 | 29 |
| Kozeluch | 20 | 20 |
| J. B. de Boismortier | 15 | 15 |
| Quantz | 14 | 14 |
| G. B. Gervasio | 12 | 12 |
| E. Barbella | 9 | 9 |
| W.F. Bach | 9 | 9 |
| Albinoni | 6 | 5 |
| Boccherini | 6 | 6 |
| Geminiani | 6 | 6 |
| Pleyel | 6 | 6 |
| Saint-Georges | 6 | 6 |
| A. Rolla | 4 | 4 |
| G. Giuliano | 4 | 4 |
| Leclair | 4 | 4 |
| A. Kuhnel | 3 | 3 |
| Dittersdorf | 3 | 3 |
| H. Eccles | 3 | 3 |
| C. Cecere | 2 | 2 |
| D. Caudioso | 2 | 2 |
| F. Devienne | 2 | 2 |
| G. Gabellone | 2 | 2 |
| Giovanni Battista Viotti | 2 | 2 |
| J. Pezelius | 2 | 2 |
| Locatelli | 2 | 2 |
| Stamitz | 2 | 2 |
| Tartini | 2 | 2 |
| B. Marcello | 1 | 1 |
| D. Speer | 1 | 1 |
| Franz Anton Hoffmeister | 1 | 1 |
| François Joseph Gossec | 1 | 1 |
| Luigi Cherubini | 1 | 1 |
| T. Baltzar | 1 | 1 |
| Valentini | 1 | 1 |

### Per composer (negative_, modern_, chopin)
| composer | files | loads |
|---|---|---|
| Chopin | 76 | 76 |
| Beethoven | 71 | 71 |
| Satie | 42 | 42 |
| Mendelssohn | 16 | 16 |
| Vaughan Williams | 15 | 15 |
| Debussy | 10 | 9 |
| Ravel | 7 | 7 |
| Béla Bartók | 2 | 2 |
| G. Fauré | 2 | 2 |
| Alexander von Zemlinsky | 1 | 1 |
| Amy Beach | 1 | 1 |
| Charles Koechlin | 1 | 1 |
| Ernest John Moeran | 1 | 1 |
| Erwin Schulhoff | 1 | 1 |
| Frank Bridge | 1 | 1 |
| Frederick Delius | 1 | 1 |
| G. T. Holst | 1 | 1 |
| Johanna Müller-Hermann | 1 | 1 |
| Juan Crisóstomo de Arriaga | 1 | 1 |

### Per licence
| licence | files | loads |
|---|---|---|
| CCARH MuseData licence (copyright CCARH, redistribution restricted; treat as copyrighted) | 1038 | 1017 |
| CC BY-NC-SA 4.0 | 381 | 381 |
| Public Domain | 198 | 194 |
| unclear (kernScores / craigsapp repository; see repo LICENSE/README) | 137 | 137 |
| Creative Commons Attribution-ShareAlike 3.0 | 100 | 100 |
| CC0 1.0 (as declared by MuseScore uploader) | 54 | 52 |
| Creative Commons Attribution-ShareAlike 4.0 | 37 | 37 |
| CC0 1.0 | 28 | 28 |
| CC0 1.0 (as declared by MuseScore uploader); PDMX flags a licence conflict -> unclear | 15 | 15 |
| copyrighted in life+70 countries (composer d. 1958; PD in US/Canada only); uploader declared cc-zero | 15 | 15 |
| Creative Commons Attribution 4.0 | 14 | 14 |
| Creative Commons Attribution-ShareAlike 2.5 | 11 | 11 |
| Public Domain Mark (as declared by MuseScore uploader) | 11 | 11 |
| unclear (no licence file; craigsapp kern) | 6 | 6 |
| Creative Commons Attribution 3.0 | 2 | 2 |
| CC0 1.0 (as declared by MuseScore uploader); composer d. 1937, PD in life+70 countries since 2008 | 1 | 1 |