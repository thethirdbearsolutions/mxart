#!/bin/bash
# Rebuilds the `sacred` corpus from scratch: downloads sources into _work/dl, converts to MIDI under midi/<subset>/,
# then writes manifest.json (with mxart load validation). Scripts live in _work/scripts/.
# Needs: python3 with music21 (10.x) and mido, git, curl, abc2midi (apt-get install -y abcmidi).
# Run time: roughly 40-50 minutes on a busy 4-core machine (JRP kern conversion and the rate-limited shapenote.net download dominate).
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"; W="$ROOT/_work"; S="$W/scripts"; DL="$W/dl"
SHAPENOTE_MAX="${SHAPENOTE_MAX:-100000}"   # cap on files fetched from shapenote.net (2136 listed; 58 gave HTTP 404 in this run)
mkdir -p "$DL" "$ROOT/midi"; cd "$W"
command -v abc2midi >/dev/null || { apt-get update -qq; apt-get install -y abcmidi; }

# --- downloads -------------------------------------------------------------------------------------------
mkdir -p "$DL/openhymnal"; ( cd "$DL/openhymnal"
  [ -f OpenHymnal2026.11-abc.zip ] || curl -sS -m 180 -A generic-client -O https://openhymnal.org/OpenHymnal2026.11-abc.zip
  rm -rf abc; unzip -q -o OpenHymnal2026.11-abc.zip -d abc )
clone() { [ -d "$DL/$2" ] || git clone -q --depth 1 "$1" "$DL/$2"; }
clone https://github.com/josquin-research-project/jrp-scores jrp-scores
clone https://github.com/freehymns/hymns freehymns_hymns
clone https://github.com/AlanWMueller/hymns AlanWMueller_hymns
sparse() { # url dir patterns...   (blob-less sparse clone: only the listed patterns are downloaded)
  local url="$1" dir="$2"; shift 2
  [ -d "$DL/$dir" ] && return
  git clone -q --depth 1 --filter=blob:none --no-checkout "$url" "$DL/$dir" && ( cd "$DL/$dir" && git sparse-checkout set --no-cone "$@" && git checkout -q ); }
sparse https://github.com/magdalenesacredmusic/English-Hymns eh '*.mid' '*.midi' '*.ly' '*.ily' 'README*'
sparse https://github.com/edjw/shapenote-compositions snc '*.midi' '*.ly' 'README*'
sparse https://github.com/gregorio-project/GregoBase gregobase 'gregobase_online.sql' 'README.md'
python3 -I "$S/shapenote_fetch.py" "$ROOT" "$SHAPENOTE_MAX" > "$W/shapenote_fetch.log" 2>&1 &   # polite, sequential, in background
SN_PID=$!

# --- conversions -----------------------------------------------------------------------------------------
python3 "$S/jobs_m21corpus.py" "$ROOT"          # bach chorales, monteverdi, josquin(abc) from music21's corpus
python3 "$S/jobs_kern.py" "$ROOT"               # palestrina (music21 corpus) + JRP kern, with voice names from the kern
for j in chorales misc palestrina jrp; do python3 "$S/m21conv.py" "$W/jobs_$j.json" "$W/res_$j.jsonl" 3; done
python3 -I "$S/abcconv.py" "$ROOT"              # Open Hymnal + freehymns ABC via abc2midi
python3 -I "$S/lymidi.py" "$ROOT"               # LilyPond-built MIDI from English-Hymns and shapenote-compositions
python3 -I "$S/gabcconv.py" "$ROOT" 400         # stratified 400-chant sample from the GregoBase dump
wait $SN_PID
python3 "$S/jobs_extra.py" "$ROOT"              # shapenote.net mxl + AlanWMueller mxl
python3 "$S/m21conv.py" "$W/jobs_extra.json" "$W/res_extra.jsonl" 3
python3 "$S/build_manifest.py" "$ROOT"
