# Reference corpora (collected 2026-12-05)

Human-written music as MIDI, to measure the lint against. The MIDI files are NOT in this repo:
most carry a licence that is unclear, non-commercial or restricted. Each set's `manifest.json` lists
every file with its source and licence, its `README.md` says what was and was not found, and its
fetch script rebuilds it. `BRIEF.md` is the instruction every collector was given.

| set | files | load in mxart | licence mix (files) |
|---|---|---|---|
| folk | 13988 | 13981 | unclear 9652, non-commercial 4283, open or public domain 30, copyrighted or restricted 23 |
| sacred | 7266 | 7260 | copyrighted or restricted 2538, non-commercial 2324, unclear 1472, open or public domain 932 |
| dance | 1245 | 1244 | unclear 993, non-commercial 179, open or public domain 73 |
| chamber | 2048 | 2021 | copyrighted or restricted 1053, open or public domain 455, non-commercial 382, unclear 158 |
| chiptune | 6604 | 6473 | copyrighted or restricted 6604 |

Known gaps: Geminiani (6 small transcriptions; IMSLP has symbolic files behind a captcha); ensemble
dance music (Susato, Praetorius); true chip data for Game Boy, C64 and SNES; spirituals and gospel;
The Session was not used because its licence forbids processing with language models. The NES
files have no tempo or bar grid, so rhythm measures on them mean nothing until tempo is estimated.
The fetch scripts were assembled from steps run by hand and most have not been rerun end to end.
