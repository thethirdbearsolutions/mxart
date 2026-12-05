#!/bin/sh
# Rebuild the chamber corpus from scratch: clone sources, fetch Mutopia + PDMX, convert, validate, write manifest.json.
# Needs: git, curl, python3 with music21 (10.x) and mido, /home/user/mxart-repo (validator), /home/user/openscore/stringquartets (clone of OpenScore/StringQuartets).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); W="$HERE/_work"; mkdir -p "$W/src" "$W/mutopia" "$W/pdmx"; cd "$W/src"
c() { d=$(echo "$2" | tr / _); [ -d "$1$d" ] || git clone -q --depth 1 "$3/$2" "$1$d"; }
for r in musedata/humdrum-haydn-quartets musedata/humdrum-mozart-quartets musedata/humdrum-corelli musedata/vivaldi \
         craigsapp/beethoven-string-quartets craigsapp/bach-musical-offering craigsapp/mozart-piano-sonatas craigsapp/haydn-piano-sonatas \
         craigsapp/chopin-preludes craigsapp/chopin-mazurkas \
         DCMLab/pleyel_quartets DCMLab/couperin_concerts DCMLab/bach_solo DCMLab/mendelssohn_quartets DCMLab/jc_bach_sonatas DCMLab/wf_bach_sonatas \
         DCMLab/cpe_bach_keyboard DCMLab/handel_keyboard DCMLab/kozeluh_sonatas DCMLab/couperin_clavecin DCMLab/scarlatti_sonatas DCMLab/bach_en_fr_suites \
         DCMLab/debussy_suite_bergamasque DCMLab/ravel_piano; do c "" "$r" https://github.com; done
# CCARH MuseData stage2 master data (large: 0.3-0.6 GB each)
for r in vivaldi bach handel mozart; do [ -d "bb_$r" ] || git clone -q --depth 1 "https://bitbucket.org/musedata/$r" "bb_$r"; done
[ -d /home/user/openscore/stringquartets ] || git clone -q --depth 1 https://github.com/OpenScore/StringQuartets /home/user/openscore/stringquartets
# Mutopia: per-composer search tables, then .mid / -mids.zip per piece (about 0.55 s between requests)
[ -f "$W/mutopia/index.json" ] || python3 "$HERE/fetch_mutopia.py" "$W/mutopia"
[ -f "$W/tobis/index.json" ] || python3 "$HERE/fetch_tobis.py" "$W/tobis"   # Bach chamber works, CC BY-NC-SA
# PDMX (Zenodo 15571083): the 214 MB MIDI tarball; pdmx_selection.json lists the hand-picked files
cd "$W/pdmx"
[ -f mid.tar.gz ] || curl -s -L -o mid.tar.gz "https://zenodo.org/api/records/15571083/files/mid.tar.gz/content"
python3 -I - "$HERE/pdmx_selection.json" <<'PY'
import json, os, sys, tarfile
sel = json.load(open(sys.argv[1])); want = {s["mid"]: s for s in sel}; os.makedirs("sel", exist_ok=True)
with tarfile.open("mid.tar.gz", "r:gz") as t:
    for m in t:
        k = m.name.lstrip("./")
        if k in want:
            p = f"sel/{want[k]['i']:04d}.mid"; open(p, "wb").write(t.extractfile(m).read()); want[k]["file"] = os.path.abspath(p)
json.dump(sel, open("sel.json", "w"), indent=1, ensure_ascii=False)
PY
cd "$HERE" && python3 build.py "$HERE"      # convert + validate + manifest.json (resumable: _work/results.json)
python3 readme_stats.py "$HERE" > /dev/null   # counts -> _work/counts.md (README.md was assembled by hand from it)
