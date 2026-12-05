#!/bin/sh
# Rebuild the `folk` set from scratch: download sources, convert to MIDI, validate, write manifest.json.
# Needs: git, curl, python3 with music21 (v10) and mido; /home/user/mxart-repo for validation.
# NOT fetched on purpose: The Session (adactio/TheSession-data) - its licence forbids processing with LLM tools.
set -e
ROOT=/home/user/corpora/folk
W=$ROOT/_work
S=$ROOT/scripts
UA="Mozilla/5.0 (compatible; generic-fetch)"
mkdir -p "$W" "$ROOT/midi"
cd "$W"

# 1. clones
[ -d nottingham ] || git clone -q --depth 1 https://github.com/jukedeck/nottingham-dataset nottingham
[ -d shanties_brewingcode ] || git clone -q --depth 1 https://github.com/brewingcode/shanties shanties_brewingcode
[ -d music-score ] || git clone -q --depth 1 https://github.com/yetist/music-score music-score
if [ ! -d abc2book ]; then   # large repo (1.2 GB even sparse): only abcresources is needed
  git clone -q --depth 1 --filter=blob:none --sparse https://github.com/syntithenai/abc2book abc2book
  (cd abc2book && git sparse-checkout set abcresources)
fi
# the mirror also carries a copy of thesession.org tunes: remove unread (licence forbids LLM processing)
rm -rf abc2book/abcresources/thesession abc2book/abcresources/thesession.org.js

# 2. Terry, The Shanty Book Part I (Project Gutenberg #20774): 30 voice+piano MIDI files
mkdir -p terry
if [ ! -f terry/30paddy.midi ]; then
  curl -s -L -m 30 -A "$UA" "https://www.gutenberg.org/files/20774/20774-h/music/" -o terry/idx.html; sleep 1
  grep -o 'href="[0-9][^"]*\.midi"' terry/idx.html | cut -d'"' -f2 | while read f; do
    curl -s -m 30 -A "$UA" -o "terry/$f" "https://www.gutenberg.org/files/20774/20774-h/music/$f"; sleep 0.6
  done
fi

# 3. convert
rm -rf "$ROOT/midi"; mkdir -p "$ROOT/midi"
python3 "$S/shanty_select.py"            # keyword-select shanty/sea-song ABC from the mirrors -> _work/shanty_abc/
python3 "$S/make_jobs.py"                # job lists (music21 corpus books, Essen sample, shanty books)
python3 "$S/mid_import.py"               # Terry + Nottingham ready-made MIDI -> rows_mid.json
python3 "$S/abc2mid.py" jobs_shanty.json rows_shanty.json
python3 "$S/abc2mid.py" jobs_fiddle.json rows_fiddle.json     # slow: ~4400 tunes through music21
python3 "$S/abc2mid.py" jobs_song.json   rows_song.json
python3 "$S/build_manifest.py"           # de-dup, manifest.json, _work/failures.json
