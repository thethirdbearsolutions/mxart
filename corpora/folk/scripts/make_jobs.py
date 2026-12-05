#!/usr/bin/env python3
"""Write the job lists for abc2mid.py (music21 corpus fiddle/air books, Essen songs, shanty books)."""
import music21, os, glob, json, re
W = '/home/user/corpora/folk/_work'
C = os.path.join(os.path.dirname(music21.__file__), 'corpus')
ESSEN_SAMPLE = None     # max tunes per Essen file (even stride); None = all 8514
m21 = 'music21 corpus (github.com/cuthbertLab/music21, corpus/%s)'
jobs = []
for f in sorted(glob.glob(C + '/ryansMammoth/*.abc')):
    jobs.append(dict(abc=f, subset='fiddle', collection="Ryan's Mammoth Collection (Boston, 1883)", source=m21 % 'ryansMammoth',
        licence='public domain (1883 edition); ABC transcription by John Chambers, no stated licence', year=1883, prefix='ryans',
        region='USA (Boston)', instrumentation='fiddle melody line'))
for f in sorted(glob.glob(C + '/oneills1850/*.abc')):
    jobs.append(dict(abc=f, subset='fiddle', airs_subset='airs', collection="O'Neill's Music of Ireland (1850 melodies), Chicago 1903",
        source=m21 % 'oneills1850', licence='public domain (1903 edition); ABC transcription by John Chambers et al., no stated licence',
        year=1903, prefix='oneill', region='Ireland', instrumentation='melody line', uniq=True))
for f in sorted(glob.glob(C + '/airdsAirs/*.abc')):
    b = os.path.basename(f)[:-4]
    jobs.append(dict(abc=f, subset='fiddle', airs_subset='airs', collection="Aird's Airs (Glasgow, 1778-1801), " + b, source=m21 % 'airdsAirs',
        licence='public domain (18th-c. edition); ABC transcription by Jack Campin, no stated licence', year=1782, prefix='aird-' + b,
        region='Scotland (Glasgow print; Scotch, English, Irish and foreign airs)', instrumentation='melody line (fife/violin/flute)', uniq=True))
for f, nm, yr, reg in [('northumbrianminstrelsyopus.abc', 'Northumbrian Minstrelsy (Bruce & Stokoe, 1882)', 1882, 'England (Northumberland)'),
                       ('americanfifeopus.abc', 'Colonial and Civil War American Fife Music (ed. Jack Campin)', None, 'USA')]:
    jobs.append(dict(abc=C + '/miscFolk/' + f, subset='fiddle', airs_subset='airs', collection=nm, source=m21 % 'miscFolk',
        licence='public domain tunes; ABC transcription, no stated licence', year=yr, prefix=f[:8], region=reg,
        instrumentation='melody line', uniq=True))
json.dump(jobs, open(W + '/jobs_fiddle.json', 'w'))

jobs = []
for f in sorted(glob.glob(C + '/essenFolksong/*.abc')):
    b = os.path.basename(f)[:-4]
    jobs.append(dict(abc=f, subset='song', collection='Essen Folksong Collection, file ' + b,
        source=m21 % 'essenFolksong' + '; originally esac-data.org, ABC by Seymour Shlien',
        licence='unclear (Essen/EsAC: non-commercial distribution permitted per music21 corpus licence note)', year=None,
        prefix='essen-' + b, genre='folk song', instrumentation='voice melody line', uniq=True, keep_R=True, sample=ESSEN_SAMPLE,
        note=('Essen file sampled at even stride, max %s tunes per file' % ESSEN_SAMPLE) if ESSEN_SAMPLE else None))
json.dump(jobs, open(W + '/jobs_song.json', 'w'))

if os.path.exists(W + '/shanty_sel.json'):
    m = json.load(open(W + '/shanty_sel.json'))['meta']
    names = {'dtrad': 'Digital Tradition (Mudcat) tunes, ABC conversion', 'folkinfo': 'folkinfo.org song database',
             'jc': "John Chambers' ABC collection (various contributors)"}
    jobs = [dict(abc=W + '/shanty_abc/%s.abc' % s, subset='shanties', collection=names[s], source=m[s][0], licence=m[s][1], year=None,
                 prefix=s, genre='sea song', instrumentation='voice melody line', uniq=True, keep_R=True,
                 region='British Isles / North America (maritime)',
                 note='selected by title/header keyword match (scripts/shanty_select.py), not hand-verified') for s in ('dtrad', 'folkinfo', 'jc')]
    jobs.append(dict(abc=W + '/shanty_abc/brewingcode.abc', subset='shanties', collection='brewingcode/shanties songbook',
        source='https://github.com/brewingcode/shanties (songs/*.txt, ABC)',
        licence='unclear (repo has no licence; mostly traditional songs, a few modern copyrighted songs - see note)', year=None,
        prefix='brewingcode', genre='shanty', instrumentation='voice melody line', uniq=True, region='maritime',
        note='singing-group songbook transcription'))
    json.dump(jobs, open(W + '/jobs_shanty.json', 'w'))
