#!/usr/bin/env python3
"""Merge conversion results into manifest.json, validating every MIDI with mxart.load_any. usage: build_manifest.py <root>"""
import os, sys, json, glob, re, collections
root = sys.argv[1]; W = root + '/_work'
sys.path.insert(0, '/home/user/mxart-repo')
try: import mxart
except Exception as e: mxart = None; print('mxart import failed', e)
def loads(p):
    if mxart is None: return None
    try: return bool(mxart.load_any(p))
    except BaseException as e: return False
def yr(s):
    m = re.search(r'\b(1[0-9]{3}|20[0-2][0-9])\b', s or ''); return int(m.group(1)) if m else None
SN = {'southern-harmony': ('The Southern Harmony (W. Walker, 1835/1854)', 'public domain (1854 tunebook); transcription by B. Moore et al., no licence stated'),
      'denson': ('The Sacred Harp, 1991 Denson edition', 'unclear (mostly 18th-19th c. public-domain tunes, but the 1991 edition also has 20th-c. copyrighted tunes; transcription licence not stated)'),
      'cooper': ('The Sacred Harp, Cooper edition', 'unclear (mixed public-domain and 20th-c. tunes; transcription licence not stated)'),
      'sh2025': ('The Sacred Harp, 2025 edition (new tunes)', 'copyrighted'), 'new': ('new shape-note compositions', 'copyrighted'),
      'jlwhite': ('The Sacred Harp, J. L. White edition (1911)', 'public domain (1911); transcription licence not stated'),
      'harmonia-sacra': ('Harmonia Sacra', 'unclear'), 'new-harp': ('The New Harp of Columbia', 'unclear'),
      'christian-harmony-10': ('The Christian Harmony', 'unclear'), 'christian-harmony-al': ('The Christian Harmony (Alabama)', 'unclear'),
      'christian-harmony-nc': ('The Christian Harmony (Carolina)', 'unclear'), 'misc': ('miscellaneous shape-note', 'unclear'),
      'west_gallery': ('West Gallery', 'unclear'), 'carols': ('carols', 'unclear')}
man = []; seen = set()
for rf in sorted(glob.glob(W + '/res_*.jsonl')):
    for line in open(rf):
        r = json.loads(line)
        if not r.get('ok') or not os.path.exists(r['out']) or r['out'] in seen: continue
        seen.add(r['out'])
        s = r['subset']; refs = r.get('refs') or {}; note = []; e = dict(file=os.path.relpath(r['out'], root), subset=s)
        col = r.get('collection'); name = os.path.basename(r['out'])
        if s == 'chorales':
            e.update(composer='J. S. Bach', title='Chorale BWV ' + r['bwv'], year=None, genre='four-part chorale', instrumentation='SATB voices',
                     licence='public domain (music); encoding distributed with music21 (BSD-3-Clause)', bwv=r['bwv'])
            if r['n_parts'] != 4: note.append('%d parts in source (chorale with obbligato instruments or reduced score)' % r['n_parts'])
        elif s == 'monteverdi_secular':
            e.update(composer='Claudio Monteverdi', title=(r.get('m21_title') or r.get('m21_movementName') or name), year={'3': 1592, '4': 1603, '5': 1605}.get(name.split('_')[1]),
                     genre='madrigal (secular)', instrumentation='%d voices' % r['n_parts'], licence='public domain (music); encoding distributed with music21 (BSD-3-Clause)')
            note.append('Madrigals book %s; year is book publication year' % name.split('_')[1])
        elif name.startswith('palestrina_'):
            e.update(composer='Giovanni Pierluigi da Palestrina', title='%s: %s%s' % (refs.get('OPR', '?'), refs.get('OMD', name), (' - ' + refs['OTL']) if refs.get('OTL') else ''),
                     year=None, genre='mass movement', instrumentation='%d voices a cappella' % r['n_parts'],
                     licence='public domain (music); encoding distributed with music21 (BSD-3-Clause; kern originally from CCARH/KernScores)')
            note.append('mass sections are split into separate files in the source (one file per section)')
        elif name.startswith('josquin_m21_'):
            e.update(composer='Josquin des Prez' if 'Ockeghem' not in name or 'Deploration' in name else 'Josquin des Prez', title=r.get('m21_title') or name, year=None,
                     genre='chanson/motet', instrumentation='%d voices' % r['n_parts'], licence='public domain (music); encoding distributed with music21 (BSD-3-Clause)')
            note.append('mostly secular chansons; ABC encoding')
        elif name.startswith('jrp_'):
            import html
            coa = refs.get('COA') or refs.get('COA1')
            e.update(composer=html.unescape(refs.get('COM') or (coa + ' (attributed; authorship doubtful)' if coa else 'Anonymous')), title=html.unescape(' - '.join(x for x in (refs.get('OPR'), refs.get('OTL')) if x) or name), year=None,
                     genre=refs.get('AGN', 'unknown'), instrumentation='%d voices' % r['n_parts'], licence='CC BY-NC 4.0 (Josquin Research Project encoding); music public domain')
            if refs.get('CDT'): note.append('composer dates ' + refs['CDT'])
            if refs.get('COM') and refs.get('COA'): note.append('also attributed to: ' + html.unescape(refs['COA']))
        elif s == 'hymns' and col == 'openhymnal':
            lic = r.get('licence_raw') or ''
            e.update(composer=r['composer'], title=r['title'], year=r.get('year'), genre='hymn', instrumentation='%d voices (SATB hymn setting)' % r['n_parts'] if r['n_parts'] == 4 else '%d voice tracks' % r['n_parts'],
                     licence='public domain' if lic.lower().startswith('public domain') else (lic or 'unclear'))
            note.append('layout ' + r.get('layout', '')); note.append(r.get('credit', '')[:200])
            if r.get('abc2midi_errors'): note.append('abc2midi reported %d errors' % r['abc2midi_errors'])
        elif s == 'hymns' and col == 'freehymns':
            lic = (r.get('licence_raw') or '').strip(' ,')
            e.update(composer=r['composer'], title=r['title'].title(), year=r.get('year'), genre='hymn / gospel song', instrumentation='%d voices (SATB hymn setting)' % r['n_parts'] if r['n_parts'] == 4 else '%d voice tracks' % r['n_parts'],
                     licence='public domain' if re.sub(r'\s+', ' ', lic).lower() == 'public domain' else ('unclear (source says: %s)' % lic if lic else 'unclear (no terms stated in file)'))
            note.append('title is the tune name; ' + r.get('text_note', '')); note.append(r.get('credit', '')[:160])
            if r.get('abc2midi_errors'): note.append('abc2midi reported %d errors' % r['abc2midi_errors'])
        elif col == 'bluebook':
            e.update(composer=r.get('m21_composer') or 'unknown', title=r['title'], year=None, genre='hymn / gospel song', instrumentation='%d parts' % r['n_parts'], licence='unclear')
            note.append('MusicXML from a personal hymn-book website repo; no licence, some songs may be in copyright; mostly keyboard-style two-staff scores, a few SATB')
        elif s == 'hymns_twostaff' and col != 'bluebook':
            e.update(composer=r['composer'], title=r['title'], year=r.get('year'), genre='hymn' if r['folder'] not in ('Service Chants', 'Liturgical items') else 'liturgical chant setting',
                     instrumentation='organ/choir hymn setting on 2 staves', licence='music believed public domain in the US; LilyPond source CC BY-NC 4.0' if r.get('pd_claim') else 'unclear (repo-wide: music believed PD in US, source CC BY-NC 4.0)')
            note.append('LilyPond-built MIDI shipped in the repo; SATB is merged onto %d staff tracks (S+A, T+B), so tracks != voices' % r['n_parts'])
        elif s == 'shapenote_modern':
            e.update(composer='edjw (repo owner; see source)', title=r['title'], year=r.get('year'), genre='shape-note (Sacred Harp style) composition, contemporary', instrumentation='4 voices (treble, alto, tenor, bass)',
                     licence='copyrighted (contemporary compositions, no licence in repo)')
            note.append('LilyPond-built MIDI; extra "-low" tracks are octave doublings of treble/tenor, so track count (%d) > 4 voices; year from folder name' % r['n_parts'])
        elif s == 'shapenote':
            book, lic = SN.get(r['section'], ('shape-note', 'unclear'))
            e.update(composer=r.get('m21_composer') or 'trad./unknown', title=r['title'], year=yr(r.get('m21_composer')), genre='shape-note tune', instrumentation='%d voices' % r['n_parts'], licence=lic)
            note.append('book: %s; title prefixed with page number; composer field is the attribution line from the transcription (may be a source tunebook); written pitch (tenor/treble are sung in both octaves); no text underlay in file' % book)
        elif s == 'chant':
            e.update(composer='trad.', title=r['title'], year=None, genre='plainchant (%s%s)' % (r['office_part'], ', mode ' + r['mode'] if r.get('mode') else ''), instrumentation='unison voice',
                     licence='unclear (GregoBase: melody public domain, marked not copyrighted in the database; edition "%s")' % (r.get('version') or '?'))
            note.append('monophonic; rhythm is NOT in the source: every note is an eighth, dotted notes doubled, divisiones become rests; converted by own simple gabc reader')
        else:
            e.update(composer='unknown', title=name, year=None, genre='unknown', instrumentation='', licence='unclear')
        e.update(source=r['source'], source_format=r['source_format'])
        e['n_parts'] = r['n_parts']; e['part_names'] = r.get('part_names'); e['has_text'] = bool(r.get('has_text') or r.get('src_text'))
        if r.get('conv_note'): note.append(r['conv_note'])
        e['note'] = '; '.join(x for x in note if x and x.strip())
        e['loads'] = loads(r['out'])
        man.append(e)
man.sort(key=lambda x: x['file'])
json.dump(man, open(root + '/manifest.json', 'w'), indent=1, ensure_ascii=False)
c = collections.Counter(m['subset'] for m in man)
four = collections.Counter(m['subset'] for m in man if m['n_parts'] == 4)
txt = collections.Counter(m['subset'] for m in man if m['has_text'])
fail = collections.Counter(m['subset'] for m in man if not m['loads'])
print('%-22s %6s %6s %6s %6s' % ('subset', 'files', '4part', 'text', 'noload'))
for k in sorted(c): print('%-22s %6d %6d %6d %6d' % (k, c[k], four[k], txt[k], fail[k]))
print('%-22s %6d %6d %6d %6d' % ('TOTAL', len(man), sum(four.values()), sum(txt.values()), sum(fail.values())))
on_disk = set(os.path.relpath(p, root) for p in glob.glob(root + '/midi/*/*.mid')); inman = set(m['file'] for m in man)
print('midi on disk not in manifest:', len(on_disk - inman), '; manifest entries without file:', len(inman - on_disk))
