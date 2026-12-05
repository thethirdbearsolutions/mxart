# Corpus brief (shared by all collectors)

Goal: reference corpora of HUMAN-written music, as MIDI, to measure a music linter against.
Each collector owns ONE directory under /home/user/corpora/<set>/ and writes nothing elsewhere
(scratch goes in /home/user/corpora/<set>/_work/).

## Output, per set

    /home/user/corpora/<set>/midi/<subset>/<piece>.mid     one file per piece or movement
    /home/user/corpora/<set>/fetch.sh  (or fetch.py)       reruns the whole download + conversion from scratch
    /home/user/corpora/<set>/manifest.json                 a list of objects, one per MIDI file:
        {"file": "midi/<subset>/<piece>.mid", "subset": "...", "composer": "... or 'trad.'",
         "title": "...", "year": 1700 or null, "genre": "...", "instrumentation": "...",
         "source": "URL or repo", "source_format": "kern|abc|mxl|ly-midi|mid|...",
         "licence": "exact licence or 'public domain' or 'unclear' or 'copyrighted'",
         "note": "anything odd"}
    /home/user/corpora/<set>/README.md                     what was got, from where, counts per subset,
                                                           what you looked for and could NOT get, licence caveats

## Rules

- Symbolic sources only (kern, ABC, MusicXML, MIDI, LilyPond-built MIDI). No audio, no PDF.
- Prefer sources with a clear open licence or public-domain edition. Still collect a set whose licence
  is unclear or copyrighted if it is the only route to the genre, but mark every file's "licence"
  honestly. Nothing here is being republished; licence decides what may later be committed.
- Prefer scores encoded from editions (quantised) over performance MIDI. Mark performance MIDI in "note".
- Convert non-MIDI with music21 (installed, v10) or abc2midi if you can install it; one piece or
  movement per file; keep parts as separate tracks with their names.
- Validate every MIDI: run
      python3 -c "import sys; sys.path.insert(0,'/home/user/mxart-repo'); import mxart; d=mxart.load_any(sys.argv[1]); print(bool(d))" FILE
  and record in the manifest "loads": true/false. Keep files that fail (the tool's limits are a finding), but count them in the README.
- Network: outbound HTTPS goes through a proxy. `git clone https://github.com/<public repo>` works.
  If a tool fails TLS or gets 403/407, read /root/.ccr/README.md. Never disable TLS verification.
  Be polite: no more than about 2 requests a second to any one site, and do not crawl whole sites
  when a bulk download or a git repo exists. Identify as a generic client; send no personal details.
- Do not install heavy toolchains for one small set; say what was skipped and why.
- Time box: about 30 to 40 minutes of work. Breadth with honest manifests beats one perfect set.
- Final report (your last message): counts per subset, sources that worked, sources that failed and why,
  licence caveats, and anything surprising. Raw facts; no need for prose polish.

## Already on disk (do not re-fetch)

/home/user/mxbench/human/: Bach chorales (36), Corelli trio sonatas (146 movements, DCMLab),
Haydn quartets, Saint-Georges quartets (OpenScore), Buxtehude, Hummel op. 67 preludes, 34 Essen folk songs.
Clones: /home/user/openscore/stringquartets, /home/user/craigsapp/hummel-preludes, /home/user/dcmlab/corelli.
music21's own corpus (python: music21.corpus) includes ryansMammoth (1059 fiddle tunes), oneills1850,
airdsAirs, essenFolksong (31 files, thousands of songs), palestrina (1318), monteverdi (97), trecento (103),
josquin, bach (433), haydn, mozart, handel.
