# chiptune corpus

Game music for sound chips, as MIDI. 6604 files, 107 MB. Rebuild: `python3 fetch.py` (about 20 min, mostly
the polite 0.55 s delay per VGMusic file; `--no-fan` gives NES-MDB only in under 2 min).

Everything here is **copyrighted game music**. Nothing is openly licensed. Research use only; do not commit or republish.

## Counts

| subset | platform | origin | files | validator loads |
|---|---|---|---|---|
| `nes` | NES/Famicom 2A03 | chip extraction (NES-MDB) | 5150 | 5146 |
| `uematsu` | NES/Famicom 2A03 | chip extraction (NES-MDB) | 128 | 128 |
| `uematsu` | SNES | FAN transcription (VGMusic) | 684 | 612 |
| `uematsu` | Game Boy | FAN transcription (VGMusic) | 55 | 53 |
| `gameboy_fan` | Game Boy | FAN transcription (VGMusic) | 270 | 246 |
| `c64_fan` | Commodore 64 | FAN transcription (VGMusic) | 317 | 288 |
| total | | | 6604 | 6473 (98.0%) |

Chip-extracted files: 5278, of which 5274 load (99.92%). Fan files: 1326, of which 1199 load (90.4%).

Only the NES-MDB files are true chip data with true channels. All Game Boy, C64 and SNES files are fan
transcriptions by ear into General MIDI; their channels are the sequencer's choice, not the chip's.
Manifest fields beyond the brief's: `platform`, `game`, `game_id`, `track`, `track_no`, `extraction`
(`chip` or `fan`), `nesmdb_split`, `vgm_pack`, `sequencer`, `loads`, `load_error`.

### `uematsu` subset

| game | year | platform | origin | files |
|---|---|---|---|---|
| Final Fantasy | 1987 | NES | chip | 21 |
| Final Fantasy II | 1988 | Famicom | chip | 24 |
| Final Fantasy III | 1990 | Famicom | chip | 59 |
| King's Knight | 1986 | NES | chip | 9 |
| Rad Racer | 1987 | NES | chip | 6 |
| Aliens: Alien 2 | 1987 | FDS | chip | 9 |
| Final Fantasy IV | 1991 | SNES | fan | 134 |
| Final Fantasy V | 1992 | SNES | fan | 142 |
| Final Fantasy VI | 1994 | SNES | fan | 408 |
| The Final Fantasy Legend | 1989 | Game Boy | fan | 17 |
| Final Fantasy Legend II (Uematsu with Kenji Ito) | 1990 | Game Boy | fan | 38 |

FF I-III are identified by NES-MDB game id (117, 118, 119) and the dataset's composer metadata. The three
non-FF NES games are included because NES-MDB credits Uematsu as sole composer; filter on `game` to drop them.
NES-MDB also credits Uematsu jointly (with Hibiki Godai) on Thexder; that stays in `nes`.
The fan files for FF IV-VI contain many duplicate sequencings of the same track (408 files for FF VI's
roughly 60 tracks), plus some remixes and medleys; they are not deduplicated. Composer and year on fan files
were assigned by the collector from general knowledge; VGMusic gives only game, track title and sequencer.

## Source 1: NES-MDB (worked)

https://github.com/chrisdonahue/nesmdb (Donahue, Mao, McAuley, ISMIR 2018). MIDI archive and composer
metadata are on Google Drive; plain `uc?export=download&id=` downloads worked through the proxy without
an interstitial, and both SHA-256 sums match those in the repo README. 5278 tracks from 397 games; every
file has a composer credit (none unknown), kept in the manifest together with the train/valid/test split
and the VGMRips pack URL. `year` is null except in `uematsu` (the dataset gives no years).

Format facts, measured on all 5278 files:
- Type 1, 4 named tracks every time: `p1`, `p2`, `tr`, `no` (plus a conductor track). The DPCM sample channel is not in the dataset.
- **Expressive timing, not quantised.** 22050 ticks per beat at a fixed 120 bpm, i.e. 44100 ticks per second
  (audio sample clock). There is no real tempo, metre or bar grid in the files; the 4/4 time signature is a placeholder.
- Velocity is chip volume (0-15), so velocities are tiny. CC11 and CC12 carry volume and duty-cycle changes mid-note.
- `no` is on MIDI channel 10 and its note numbers 1-16 are noise-period indices, not pitches or GM drums.
- Tracks with at least one note: p1 5075 files, p2 4970, tr 4676, no 3074.
- Duration: median 21.8 s, max 1518 s, total 46.1 h. Notes per file: median 306, max 41839.
  Many entries are jingles and sound effects: 62 files have fewer than 10 notes, 4 have none.
- Composer credits are per game, not per track (e.g. FF II lists Uematsu, J. Strauss II and Tchaikovsky).
- Game and track titles come from file names with spaces and punctuation stripped; the manifest re-inserts
  spaces at case changes, so titles are approximate ("King Kong 2 Ikarino Megaton Punch").

## Source 2: VGMusic.com (worked; last resort, fan transcription)

Listing pages for SNES, Game Boy and Commodore 64 under https://www.vgmusic.com/music/. Taken:
all files for SNES Final Fantasy II (US) = IV, Final Fantasy V, Final Fantasy III (US) = VI; all files for
Game Boy Final Fantasy Legend and Legend II; the first 2 files of every other Game Boy game (a sample,
270 of about 1980); the whole C64 section (317). 1326 requests at under 2 per second. Licence recorded as
"copyrighted/fan transcription". Quality varies: some are careful sequences, some are loose or embellished,
several are performance-style. Each file's `note` names the sequencer.

## Validator results

Run in-process over every file with the brief's `mxart.load_any`, `loads` recorded per file. Failures (131):
- 124 fan: `E_TRACKS: more than 15 pitched tracks` (72 of them in SNES Final Fantasy).
- 4 chip: `E_NO_TRACKS` (the four NES-MDB files with zero notes).
- 2 fan: `E_HEADER` tempo range; 1 fan: `E_BAD_NOTE`.

Caveat on what "loads" means for the chip files: `load_any` reads MIDI on a sixteenth-note grid derived from
ticks-per-beat. For NES-MDB that grid is 125 ms of wall-clock time and has no relation to the music's own
beat, so the files load but are re-quantised to an arbitrary grid. Any rhythm or metre measure taken from
them through this loader is not meaningful without first estimating tempo.

## Looked for and not got

- **Game Boy chip-extracted symbolic data**: no dataset found on GitHub, Zenodo or the Hugging Face dataset search.
  VGMRips (which hosts Game Boy VGM register logs, the route NES-MDB used) answers with an Anubis
  bot-check page, so packs could not be fetched. A GBS route exists (gbsplay + Thysbelon/gbs2midi, needs CPU
  emulation and a C/C++ build); not carried out.
- **C64 SID symbolic data**: no dataset found. HVSC is reachable but holds 6502 player binaries, not scores;
  converting needs a C64 emulator-based tracer (e.g. djayuffe/sid2midi-public). Not attempted.
- **SNES chip (SPC700) extraction** for FF IV-VI: only emulator-based converters (JamesDunne/vgm2midi,
  spc2midi-tsuu). Not attempted; fan MIDI used instead.
- **Zenodo**: nothing relevant except YM2413-MDB (record 7520537, CC BY 4.0 annotations, Sega Master System FM
  music with MIDI, 6.4 GB zip). Not fetched: size, and FM rather than the PSG chips asked for. It is the
  closest thing to a second NES-MDB and is worth a follow-up.
- **Openly licensed tracker chiptunes** (lead 3): not attempted in the time box.
