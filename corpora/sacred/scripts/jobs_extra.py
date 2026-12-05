#!/usr/bin/env python3
"""Job lists for the shapenote.net MusicXML files that were downloaded, and the AlanWMueller/hymns mxl files."""
import os, json, sys, glob, re
root = sys.argv[1]; W = root + '/_work'; j = []
idx = json.load(open(W + '/dl/shapenote_net/index.json'))
for it in idx:
    p = W + '/dl/shapenote_net/mxl/' + os.path.basename(it['href'])
    if not os.path.exists(p) or os.path.getsize(p) == 0: continue
    stem = os.path.basename(p)[:-4]
    j.append(dict(src=p, out='%s/midi/shapenote/%s_%s.mid' % (root, it['section'].replace('-', ''), re.sub(r'[^A-Za-z0-9]+', '_', stem)),
                  subset='shapenote', section=it['section'], title=it['title'], source='https://shapenote.net/' + it['href'] + ' (index: https://shapenote.net/music.htm)',
                  source_format='mxl', fix_transpose=True))
for p in sorted(glob.glob(W + '/dl/AlanWMueller_hymns/mxlFiles/*.mxl')):
    stem = os.path.basename(p)[:-4]
    j.append(dict(src=p, out='%s/midi/hymns_twostaff/bluebook_%s.mid' % (root, re.sub(r'[^A-Za-z0-9]+', '_', stem)), subset='hymns_twostaff', collection='bluebook', title=stem,
                  source='https://github.com/AlanWMueller/hymns (mxlFiles/%s)' % os.path.basename(p), source_format='mxl'))
json.dump(j, open(W + '/jobs_extra.json', 'w')); print(len(j))
