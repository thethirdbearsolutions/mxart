#!/usr/bin/env python3
"""Copy LilyPond-built MIDI shipped in two repos (English-Hymns, shapenote-compositions); one file per hymn.
usage: lymidi.py <root>"""
import os, sys, re, json, glob, shutil, mido, collections
root = sys.argv[1]; W = root + '/_work'; res = []
def tracks(p):
    m = mido.MidiFile(p); return [t.name for t in m.tracks if any(x.type == 'note_on' and x.velocity > 0 for x in t)]
def year_of(s):
    m = re.search(r'\b(1[0-9]{3}|20[0-2][0-9])\b', s or ''); return int(m.group(1)) if m else None
# --- English-Hymns: choose one MIDI per stem, skip layout variants (-Hymnal, -Melody) when the base exists, skip templates
E = W + '/dl/eh'; by = collections.defaultdict(list)
for p in glob.glob(E + '/*/*.mid') + glob.glob(E + '/*/*.midi'):
    by[os.path.splitext(p)[0]].append(p)
used = set()
for stem in sorted(by):
    base = re.sub(r'-(Hymnal|Melody|hymnal|melody)$', '', stem)
    if base != stem and base in by: continue
    p = sorted(by[stem], key=lambda x: (-os.path.getmtime(x), x))[0]
    name = os.path.basename(stem); folder = os.path.basename(os.path.dirname(stem))
    ly = stem + '.ly'; lytxt = open(ly, errors='replace').read() if os.path.exists(ly) else ''
    mus = re.search(r'Music:\s*(.*?)\n', lytxt); mus = re.sub(r'\\\w+|[{}"#]', ' ', mus.group(1)).strip() if mus else ''
    mus = re.sub(r'\s+', ' ', mus)
    out = '%s/midi/hymns_twostaff/eh_%s.mid' % (root, re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_')[:90])
    if out in used: continue          # same hymn name in two folders: keep the first
    used.add(out)
    try:
        nt = tracks(p); os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copyfile(p, out); ok = bool(nt)
    except Exception as e:
        nt = []; ok = False
    res.append(dict(out=out, ok=ok, subset='hymns_twostaff', title=name, composer=mus or 'unknown', year=year_of(mus), folder=folder,
                    n_parts=len(nt), part_names=nt, has_text='\\lyricmode' in lytxt or '\\addlyrics' in lytxt,
                    pd_claim='believed to be in the public domain in the United States' in lytxt,
                    source='https://github.com/magdalenesacredmusic/English-Hymns (%s)' % os.path.relpath(p, E), source_format='ly-midi'))
# --- edjw/shapenote-compositions (contemporary Sacred Harp-style compositions)
S = W + '/dl/snc'
for p in sorted(glob.glob(S + '/compositions/finished/*/*.midi')):
    name = os.path.basename(p)[:-5]
    out = '%s/midi/shapenote_modern/edjw_%s.mid' % (root, re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_'))
    ly = p[:-5] + '.ly'; lytxt = open(ly, errors='replace').read() if os.path.exists(ly) else ''
    try: nt = tracks(p); os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copyfile(p, out); ok = bool(nt)
    except Exception: nt = []; ok = False
    comp = re.search(r'composer\s*=\s*"([^"]*)"', lytxt); ti = re.search(r'\btitle\s*=\s*"([^"]*)"', lytxt)
    res.append(dict(out=out, ok=ok, subset='shapenote_modern', title=ti.group(1) if ti else name, composer=comp.group(1) if comp else 'unknown',
                    year=year_of(os.path.basename(os.path.dirname(p))[-2:] and '20' + os.path.basename(os.path.dirname(p))[-2:]) , n_parts=len(nt), part_names=nt,
                    has_text='\\lyricmode' in lytxt or '\\addlyrics' in lytxt,
                    source='https://github.com/edjw/shapenote-compositions (%s)' % os.path.relpath(p, S), source_format='ly-midi'))
with open(W + '/res_lymidi.jsonl', 'w') as f:
    for r in res: f.write(json.dumps(r) + '\n')
print(collections.Counter((r['subset'], r['ok'], r['n_parts']) for r in res))
