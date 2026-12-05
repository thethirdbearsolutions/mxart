#!/usr/bin/env python3
"""Job lists for Palestrina (music21 corpus, with voice names) and the JRP kern scores."""
import os, json, sys, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kernmeta import kern_info
from music21 import corpus
cp = os.path.dirname(corpus.__file__); root = sys.argv[1]; W = root + '/_work'
j = []
for f in sorted(os.listdir(cp + '/palestrina')):
    if not f.endswith('.krn'): continue
    refs, names, txt = kern_info(cp + '/palestrina/' + f)
    j.append(dict(src=cp + '/palestrina/' + f, out='%s/midi/renaissance/palestrina_%s.mid' % (root, f[:-4]), subset='renaissance',
                  source='music21 corpus (https://github.com/cuthbertLab/music21, music21/corpus/palestrina)', source_format='kern',
                  part_names=names, refs=refs, src_text=txt))
json.dump(j, open(W + '/jobs_palestrina.json', 'w'))
j = []
for p in sorted(glob.glob(W + '/dl/jrp-scores/*/*.krn')):
    refs, names, txt = kern_info(p)
    stem = os.path.basename(p)[:-4]; agn = refs.get('AGN', '')
    secular = bool(re.search(r'Song|Chanson|Secular|Instrumental|Frottola|Lied|Ballade|Rondeau|Virelai', agn)) and not re.search(r'Mass|Motet', agn)
    j.append(dict(src=p, out='%s/midi/%s/jrp_%s.mid' % (root, 'renaissance_secular' if secular else 'renaissance', stem),
                  subset='renaissance_secular' if secular else 'renaissance',
                  source='https://github.com/josquin-research-project/jrp-scores (%s)' % os.path.relpath(p, W + '/dl/jrp-scores'),
                  source_format='kern', part_names=names, refs=refs, src_text=txt))
json.dump(j, open(W + '/jobs_jrp.json', 'w'))
print(len(j), sum(1 for x in j if x['subset'] == 'renaissance_secular'), sum(1 for x in j if x['src_text']), sum(1 for x in j if x['part_names']))
