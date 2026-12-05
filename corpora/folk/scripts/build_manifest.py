#!/usr/bin/env python3
"""Merge rows_*.json, de-duplicate within each subset (same title + same first 20 notes), write manifest.json."""
import json, os, re, sys
from collections import Counter, OrderedDict
ROOT = '/home/user/corpora/folk'; W = ROOT + '/_work'
rows, fails = [], []
for f in ('rows_mid.json', 'rows_shanty.json', 'rows_fiddle.json', 'rows_song.json'):
    p = W + '/' + f
    if not os.path.exists(p): print('missing', f); continue
    for r in json.load(open(p)):
        (fails if r.get('_fail') else rows).append(r)
# preference order inside shanties: Terry, folkinfo, dtrad, brewingcode, jc (jc mirrors folkinfo)
pref = {'terry': 0, 'folkinfo': 1, 'dtrad': 2, 'brewingcode': 3, 'jc': 4}
rows.sort(key=lambda r: (r['subset'], pref.get(os.path.basename(r['file']).split('_')[0], 0), r['file']))
WORK = re.compile(r"shant|chant[ei]|drunken sailor|blow the man down|rio grande|shenandoah|sally brown|sant[yi] ?an|santa an|stormalong|hog.?s?.?eye|haul|paddy doyle|boney|ranzo|whiske?y johnn|hanging johnn|dead horse|hilo|leave her|south australia|a.?rovin|bully in the alley|kanaka|old chariot|lowlands away|^lowlands$|fire down below|new york girls|dance the polka|sacramento|fare.?(ye|thee|you).?well|blood red roses|cheer.?ly|donkey riding|one more day|bullgine|billy riley|liverpool judies|row,? bullies|heave away|bound to go|strike the bell|randy dandy|bold riley|congo river|blow,? boys|hundred years ago|black ?ball|paddy lay back|wild goose|shallow brown|tommy.?s gone|tom.?s gone|round the corner|huckleberry|mobile bay|john cherokee|johnny boker|long time ago|so handy|clear the track|pay me my money|cape cod girls|roll,? alabama|paddy works|jamboree|margot evans|wellerman|bully boys|billy boy|good morning,? ladies", re.I)
MODERN = {"barrett's privateers": 'Stan Rogers (1976)', 'the last shanty': 'Tom Lewis', 'bosun bill': 'Rare Ltd (Sea of Thieves, 2018)',
          'joli rouge': 'The Dreadnoughts', 'ballad of the mer': 'unknown (modern)', 'lifeboat prayer': 'unknown (modern)',
          'mercy, mercy, mercy': 'unknown (modern)', 'skipper jan rebec': 'unknown (modern?)'}
# O'Neill's 1850 has no R: fields; the book is ordered by tune type, so type by tune number
ONEILL = [(1, 625, 'airs', 'air / song'), (626, 700, 'airs', 'harp air (O\'Carolan)'), (701, 1115, 'fiddle', 'double jig'),
          (1116, 1175, 'fiddle', 'slip jig (hop jig)'), (1176, 1550, 'fiddle', 'reel'), (1551, 1775, 'fiddle', 'hornpipe'),
          (1776, 1800, 'fiddle', 'long dance / set dance'), (1801, 1850, 'fiddle', 'march / miscellaneous')]
for r in rows:
    b = os.path.basename(r['file'])
    m = re.match(r'oneill_(\d+)_', b)
    if not m: continue
    n = int(m.group(1))
    for lo, hi, sub, typ in ONEILL:
        if lo <= n <= hi:
            r['genre'] = '%s (%s)' % (typ, r.get('metre', ''))
            r['note'] = (r.get('note') or '') + "; tune type from O'Neill's section number ranges (approximate at section boundaries)"
            if lo == 626: r['composer'] = "Turlough O'Carolan (1670-1738), as attributed by O'Neill"
            new = 'midi/%s/%s' % (sub, b)
            if new != r['file']:
                os.makedirs(ROOT + '/midi/' + sub, exist_ok=True)
                if os.path.exists(ROOT + '/' + r['file']): os.replace(ROOT + '/' + r['file'], ROOT + '/' + new)
                r['file'] = new
            r['subset'] = sub
for r in rows:
    if r['subset'] == 'airs' and r['genre'].startswith('tune'):
        r['genre'] = r['genre'].replace('tune', 'air / untyped tune', 1)
rows.sort(key=lambda r: (r['subset'], pref.get(os.path.basename(r['file']).split('_')[0], 0), r['file']))
seen, out, dups, kept = set(), [], 0, set()
for r in rows:
    k = (r['subset'], r['_dedup'])
    if k in seen:
        dups += 1
        if r['file'] not in kept:
            try: os.remove(ROOT + '/' + r['file'])
            except OSError: pass
        continue
    if r['file'] in kept:      # same output name, different notes: later tune overwrote the earlier file (Ryan's only)
        dups += 1; continue
    seen.add(k); kept.add(r['file'])
    src = os.path.basename(r['file']).split('_')[0]
    if r['subset'] == 'shanties' and src != 'terry':
        kind = 'shanty' if WORK.search(r['title']) else 'sea song / forebitter'
        r['genre'] = '%s (%s)' % (kind, r.get('metre', ''))
        if src == 'brewingcode' and r['title'].lower() in MODERN:
            r['composer'] = MODERN[r['title'].lower()]
            r['licence'] = 'copyrighted (modern composed song, not traditional); transcription unlicensed'
            r['genre'] = 'modern shanty-style song (%s)' % r.get('metre', '')
    o = OrderedDict((k, r.get(k)) for k in ('file', 'subset', 'composer', 'title', 'year', 'genre', 'instrumentation', 'source',
                                              'source_format', 'licence', 'note', 'loads', 'collection', 'region', 'metre', 'key'))
    out.append(o)
missing = [o['file'] for o in out if not os.path.exists(ROOT + '/' + o['file'])]
json.dump(out, open(ROOT + '/manifest.json', 'w'), indent=1, ensure_ascii=False)
json.dump(fails, open(W + '/failures.json', 'w'), indent=1)
json.dump(missing, open(W + '/missing.json', 'w'))
print('files', len(out), 'dups removed', dups, 'conversion failures', len(fails), 'missing on disk', len(missing))
print('subset', dict(Counter(o['subset'] for o in out)))
print('loads', dict(Counter((o['subset'], o['loads']) for o in out)))
print('by collection', json.dumps(Counter((o['subset'] + ' | ' + re.sub(r', (book\d|file .*|[a-z\-]+)$', '', o['collection'])) for o in out), indent=0))
print('fail by collection', dict(Counter(re.sub(r', (book\d|file .*)$', '', f['collection']) for f in fails)))
print('fail kinds', Counter(f['error'].split(':')[0] for f in fails).most_common(6))
on_disk = sum(len(fs) for _, _, fs in os.walk(ROOT + '/midi'))
print('midi files on disk', on_disk)
