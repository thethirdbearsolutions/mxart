#!/usr/bin/env python3
"""Build job lists for the music21 built-in corpus subsets."""
import os, json, re, sys
from music21 import corpus
cp = os.path.dirname(corpus.__file__); root = sys.argv[1]; W = root + '/_work'
src = 'music21 corpus (https://github.com/cuthbertLab/music21, music21/corpus/%s)'
j = []
for f in sorted(os.listdir(cp + '/bach')):
    if f.rsplit('.', 1)[-1] in ('mxl', 'xml') and f.startswith('bwv') and not f.startswith('bwv846'):  # 846 is WTC, not a chorale; the 3 .krn files duplicate .mxl files
        stem = f.rsplit('.', 1)[0]
        j.append(dict(src=cp + '/bach/' + f, out='%s/midi/chorales/%s.mid' % (root, stem), subset='chorales', bwv=stem[3:],
                      source=src % 'bach', source_format=f.rsplit('.', 1)[-1]))
json.dump(j, open(W + '/jobs_chorales.json', 'w'))
j = []
for f in sorted(os.listdir(cp + '/palestrina')):
    if f.endswith('.krn'):
        j.append(dict(src=cp + '/palestrina/' + f, out='%s/midi/renaissance/palestrina_%s.mid' % (root, f[:-4]), subset='renaissance',
                      source=src % 'palestrina', source_format='kern'))
json.dump(j, open(W + '/jobs_palestrina.json', 'w'))
j = []
for f in sorted(os.listdir(cp + '/monteverdi')):
    if f.endswith('.mxl'):
        j.append(dict(src=cp + '/monteverdi/' + f, out='%s/midi/monteverdi_secular/%s.mid' % (root, f[:-4].replace('.', '_')), subset='monteverdi_secular',
                      source=src % 'monteverdi', source_format='mxl'))
# music21's 8 josquin .abc files are skipped: they parse to one voice per score and the works are covered by the JRP kern.
json.dump(j, open(W + '/jobs_misc.json', 'w'))
