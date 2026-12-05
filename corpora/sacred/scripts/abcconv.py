#!/usr/bin/env python3
"""ABC -> MIDI via abc2midi, one MIDI per ABC file (first tune); names voice tracks.
usage: abcconv.py <root>   (handles Open Hymnal and freehymns)"""
import os, sys, re, json, glob, subprocess, mido
root = sys.argv[1]; W = root + '/_work'
SATB = ['Soprano', 'Alto', 'Tenor', 'Bass']

def rd(p):
    b = open(p, 'rb').read()
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('latin-1')

def name_tracks(mid_path, voice_ids, satb):
    m = mido.MidiFile(mid_path); nt = []
    for t in m.tracks:
        if any(x.type == 'note_on' and x.velocity > 0 for x in t): nt.append(t)
    names = []
    for i, t in enumerate(nt):
        if satb and len(nt) == 4: nm = SATB[i]
        else: nm = 'Voice %s' % (voice_ids[i] if len(voice_ids) == len(nt) else i + 1)
        for x in list(t):
            if x.type == 'track_name': t.remove(x)
        t.insert(0, mido.MetaMessage('track_name', name=nm, time=0)); names.append(nm)
    m.save(mid_path)
    return names

def convert(src, out, satb_layouts):
    txt = rd(src); res = {}
    vids = []
    for m in re.finditer(r'^V:\s*(\S+)', txt, re.M):
        if m.group(1) not in vids: vids.append(m.group(1))
    lay = re.search(r'^(?:%%staves|%%score|I:score)\s*(.*)$', txt, re.M)
    lay = re.sub(r'\s+', ' ', lay.group(1)).strip() if lay else ''
    res['layout'] = lay; res['voice_ids'] = vids
    os.makedirs(os.path.dirname(out), exist_ok=True)
    try:
        p = subprocess.run(['abc2midi', src, '-o', out, '-silent', '-NGUI'], capture_output=True, text=True, timeout=60, errors='replace')
        if not os.path.exists(out) or os.path.getsize(out) < 30: raise RuntimeError('abc2midi produced nothing: ' + p.stdout[-200:])
        errs = [l for l in p.stdout.splitlines() if l.startswith('Error')]
        res['abc2midi_errors'] = len(errs)
        names = name_tracks(out, vids, lay.replace(' ', '') in satb_layouts)
        res['n_parts'] = len(names); res['part_names'] = names; res['ok'] = True
    except Exception as e:
        res['ok'] = False; res['error'] = str(e)[:200]
    return txt, res

def year_of(s):
    m = re.search(r'\b(1[0-9]{3}|20[0-2][0-9])\b', s or '')
    return int(m.group(1)) if m else None

out = []
# ---- Open Hymnal
for src in sorted(glob.glob(W + '/dl/openhymnal/abc/*.abc')):
    stem = os.path.basename(src)[:-4]
    dst = '%s/midi/hymns/openhymnal_%s.mid' % (root, re.sub(r'[^A-Za-z0-9_.-]', '_', stem))
    txt, r = convert(src, dst, {'(S1V1S1V2)|(S2V1S2V2)'})
    C = ' '.join(re.findall(r'^C:\s*(.*)$', txt, re.M))
    mus = re.search(r"Music:\s*(.*?)(?:Setting:|copyright:|$)", C)
    comp = re.search(r'^%OHCOMPOSER\s+(.*)$', txt, re.M); arr = re.search(r'^%OHARRANGER\s+(.*)$', txt, re.M)
    cr = re.search(r'copyright:\s*(.*?)(?:This score|$)', C)
    T = re.search(r'^T:\s*(.*)$', txt, re.M)
    r.update(src=src, out=dst, subset='hymns', collection='openhymnal', title=T.group(1).strip() if T else stem,
             composer=(comp.group(1).strip() if comp else None) or 'trad.', arranger=arr.group(1).strip() if arr else None,
             year=year_of(mus.group(1)) if mus else None, credit=C[:400], licence_raw=(cr.group(1).strip(' .') if cr else ''),
             has_text=bool(re.search(r'^w:', txt, re.M)), source='https://openhymnal.org/ (OpenHymnal2026.11-abc.zip: %s)' % os.path.basename(src),
             source_format='abc')
    out.append(r)
# ---- freehymns.org
for src in sorted(glob.glob(W + '/dl/freehymns_hymns/music/*/*.abc')):
    stem = os.path.basename(src)[:-4]
    dst = '%s/midi/hymns/freehymns_%s.mid' % (root, re.sub(r'[^A-Za-z0-9_.-]', '_', stem))
    txt, r = convert(src, dst, {'(12)(34)'})
    T = re.search(r'^T:\s*(.*)$', txt, re.M); C = re.search(r'^C:\s*(.*)$', txt, re.M); Z = re.search(r'^Z:Terms:\s*(.*)$', txt, re.M)
    S = re.search(r'^Z:Sources:\s*(.*)$', txt, re.M)
    r.update(src=src, out=dst, subset='hymns', collection='freehymns', title=T.group(1).strip() if T else stem,
             composer=(C.group(1).strip() if C else '') or 'trad.', year=year_of(C.group(1)) if C else None,
             licence_raw=Z.group(1).strip() if Z else '', credit=S.group(1).strip()[:300] if S else '',
             has_text=False, text_note='w: lines hold syllable placeholders (A1, A2 ...); real texts are separate .txt files',
             source='https://github.com/freehymns/hymns (music/%s/%s)' % (os.path.basename(os.path.dirname(src)), os.path.basename(src)),
             source_format='abc')
    out.append(r)
with open(W + '/res_abc.jsonl', 'w') as f:
    for r in out: f.write(json.dumps(r) + '\n')
import collections
print(collections.Counter((r['collection'], r['ok'], r.get('n_parts')) for r in out))
print(collections.Counter(r.get('abc2midi_errors') for r in out))
