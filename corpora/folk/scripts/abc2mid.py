#!/usr/bin/env python3
"""ABC tune-book -> one MIDI per tune (music21), with manifest rows.

usage: abc2mid.py JOBS.json OUT_ROWS.json
JOBS.json: list of {"abc": path, "subset": .., "collection": .., "source": .., "licence": ..,
                    "year": .., "prefix": .., "genre": default genre or null,
                    "region": .., "instrumentation": ..}
Run from anywhere; writes under /home/user/corpora/folk/midi/<subset>/.
"""
import sys, os, re, json, hashlib, warnings, unicodedata, copy
from multiprocessing import Pool

ROOT = '/home/user/corpora/folk'
TIMEOUT = 40   # seconds per tune; music21 occasionally loops on odd repeat structures
warnings.filterwarnings('ignore')


def split_tunes(text):
    """yield (file_header, tune_text) for each X: block"""
    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    header, cur, tunes = [], None, []
    for ln in lines:
        if re.match(r'^X:\s*\d*', ln):
            if cur:
                tunes.append(cur)
            cur = [ln]
        elif cur is None:
            if re.match(r'^[A-Za-z]:', ln) and not ln.startswith(('T:', 'K:')):
                header.append(ln)
        else:
            cur.append(ln)
    if cur:
        tunes.append(cur)
    out = []
    for t in tunes:
        # a blank line ends a tune in ABC; drop free text after it
        body = []
        seenK = False
        for ln in t:
            if not ln.strip():
                if seenK:
                    break
                continue
            if ln.startswith('K:'):
                seenK = True
            body.append(ln)
        if seenK:
            out.append((header, body))
    return out


def field(lines, k):
    vals = []
    for ln in lines:
        if ln.startswith('K:'):
            break
        if ln.startswith(k + ':'):
            vals.append(ln[2:].strip())
    return vals


def slug(s, n=60):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-').lower()
    return s[:n].strip('-') or 'untitled'


TYPES = ['slip jig', 'double jig', 'single jig', 'jig', 'reel', 'hornpipe', 'strathspey', 'polka', 'waltz',
         'march', 'clog', 'schottische', 'mazurka', 'quickstep', 'minuet', 'gavotte', 'air', 'slide',
         'barndance', 'fling', 'rant', 'galop', 'quadrille', 'contra', 'walk-around', 'set dance',
         'long dance', 'cotillion', 'country dance', 'song', 'lament', 'planxty', 'shanty', 'chantey',
         'ballad', 'breakdown', 'hop']


def guess_type(title, R, metre):
    for src in (R, title):
        s = (src or '').lower()
        for t in TYPES:
            if re.search(r'\b' + t + r's?\b', s):
                return t
    return None


def convert(job):
    (meta, idx, header, body) = job
    import music21 as m21
    sys.path.insert(0, '/home/user/mxart-repo')
    titles = field(body, 'T')
    title = titles[0] if titles else 'untitled'
    title = re.sub(r'\s+', ' ', title).strip()
    R = '; '.join(field(body, 'R') or field(header, 'R'))
    M = (field(body, 'M') or field(header, 'M') or [''])[0]
    K = ''
    for ln in body:
        if ln.startswith('K:'):
            K = ln[2:].split('%')[0].strip()
            break
    O = '; '.join(field(body, 'O') or field(header, 'O'))
    X = re.sub(r'\D', '', body[0][2:]) or str(idx)
    row = dict(subset=meta['subset'], composer='trad.', title=title, year=meta.get('year'),
               source=meta['source'], source_format='abc', licence=meta['licence'],
               collection=meta['collection'], metre=M, key=K)
    C = field(body, 'C')
    if C and not re.search(r'trad|anon|unknown', C[0], re.I):
        row['composer'] = C[0] + ' (attrib. in source; otherwise trad.)'
    notes = []
    import signal
    def _timeout(signum, frame):
        raise TimeoutError('conversion took more than %d s' % TIMEOUT)
    signal.signal(signal.SIGALRM, _timeout)
    signal.alarm(TIMEOUT)
    try:
        # keep only header lines music21 copes with; drop lyrics (w:/W:) and %% directives
        clean = [ln for ln in header if ln[:2] in ('M:', 'L:')]
        for ln in body:
            if ln.startswith(('w:', 'W:', '%')):
                continue
            clean.append(ln)
        if not any(ln.startswith('L:') for ln in clean):
            # ABC standard default unit length: metre < 0.75 -> 1/16, else 1/8
            mm = re.match(r'(\d+)/(\d+)', M or '')
            L = '1/16' if (mm and int(mm.group(1)) / int(mm.group(2)) < 0.75) else '1/8'
            ki = max(i for i, ln in enumerate(clean) if ln.startswith('K:')) if any(ln.startswith('K:') for ln in clean) else len(clean)
            ki = next(i for i, ln in enumerate(clean) if ln.startswith('K:'))
            clean.insert(ki, 'L:' + L)
            notes.append('no L: field, default ' + L + ' assumed')
        abc = '\n'.join(clean) + '\n'
        sc = m21.converter.parseData(abc, format='abc')
        if isinstance(sc, m21.stream.Opus):
            sc = sc.scores[0]
        try:
            ex = sc.expandRepeats()
            sc = ex
            notes.append('repeats expanded')
        except Exception:
            notes.append('repeats NOT expanded (music21 could not), bars as written')
        # chord symbols -> separate track
        out = m21.stream.Score()
        nchords = 0
        firstnotes = []
        for pi, p in enumerate(sc.parts):
            fl = p.flatten()
            cs = list(fl.getElementsByClass(m21.harmony.ChordSymbol))
            mel = m21.stream.Part()
            mel.partName = 'Melody' if len(sc.parts) == 1 else 'Voice %d' % (pi + 1)
            mel.insert(0, m21.instrument.Instrument(instrumentName=mel.partName))
            for el in fl:
                if isinstance(el, m21.harmony.ChordSymbol):
                    continue
                if isinstance(el, (m21.note.GeneralNote, m21.meter.TimeSignature, m21.key.KeySignature,
                                   m21.tempo.MetronomeMark)):
                    if isinstance(el, m21.note.GeneralNote) and el.duration.isGrace:
                        continue
                    try:
                        mel.insert(el.offset, el)
                    except Exception:
                        mel.insert(el.offset, copy.deepcopy(el))
                    if pi == 0 and isinstance(el, m21.note.Note) and len(firstnotes) < 20:
                        firstnotes.append((el.pitch.midi, float(el.quarterLength)))
                    elif pi == 0 and isinstance(el, m21.chord.Chord) and len(firstnotes) < 20:
                        firstnotes.append((el.pitches[-1].midi, float(el.quarterLength)))
            out.insert(0, mel)
            if cs and pi == 0:
                ch = m21.stream.Part()
                ch.partName = 'Chords'
                ch.insert(0, m21.instrument.Instrument(instrumentName='Chords'))
                end = fl.highestTime
                for i, c in enumerate(cs):
                    nxt = cs[i + 1].offset if i + 1 < len(cs) else end
                    d = nxt - c.offset
                    if d <= 0 or not c.pitches:
                        continue
                    k = m21.chord.Chord([pp.midi - 12 if pp.midi > 60 else pp.midi for pp in c.pitches])
                    k.quarterLength = d
                    ch.insert(c.offset, k)
                    nchords += 1
                if nchords:
                    out.insert(0, ch)
        if not firstnotes:
            raise ValueError('no notes')
        if nchords:
            notes.append('chord symbols realised as a separate "Chords" track')
        typ = guess_type(title, R, M) or meta.get('genre')
        subset = meta['subset']
        if meta.get('airs_subset') and typ in ('air', 'song', 'lament', 'planxty', None):
            subset = meta['airs_subset']
        row['subset'] = subset
        row['genre'] = (typ or 'tune') + (' (' + M + ')' if M else '')
        if R and meta.get('keep_R'):
            notes.append('R: ' + R)
        if O:
            row['region'] = O
        elif meta.get('region'):
            row['region'] = meta['region']
        row['instrumentation'] = meta.get('instrumentation', 'melody line') + (' + chord track' if nchords else '')
        if len(sc.parts) > 1:
            row['instrumentation'] = '%d voices' % len(sc.parts)
        name = '%s_%s_%s.mid' % (meta['prefix'], X.zfill(4), slug(title))
        d = os.path.join(ROOT, 'midi', subset)
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, name)
        n = 2
        while os.path.exists(path) and meta.get('uniq'):
            path = os.path.join(d, name[:-4] + '_%d.mid' % n)
            n += 1
        out.write('midi', fp=path)
        row['file'] = os.path.relpath(path, ROOT)
        row['_dedup'] = hashlib.md5(repr((slug(title, 200), firstnotes)).encode()).hexdigest()
        row['_nnotes'] = len(firstnotes)
        try:
            import mxart
            row['loads'] = bool(mxart.load_any(path))
        except Exception as e:
            row['loads'] = False
            notes.append('mxart load error: ' + str(e)[:80])
        if meta.get('note'):
            notes.insert(0, meta['note'])
        row['note'] = '; '.join(notes)
        signal.alarm(0)
        return row
    except Exception as e:
        signal.alarm(0)
        return dict(_fail=True, title=title, collection=meta['collection'], abc=meta['abc'], X=X,
                    error=(type(e).__name__ + ': ' + str(e))[:200])


def main():
    jobs = json.load(open(sys.argv[1]))
    tasks = []
    for meta in jobs:
        text = open(meta['abc'], encoding='utf-8', errors='replace').read()
        tunes = split_tunes(text)
        cap = meta.get('sample')
        idxs = range(len(tunes))
        if cap and len(tunes) > cap:
            # even-stride (deterministic) sample of at most `cap` tunes per file
            idxs = sorted({int(k * len(tunes) / cap) for k in range(cap)})
        for i in idxs:
            h, b = tunes[i]
            tasks.append((meta, i + 1, h, b))
    rows = []
    if len(sys.argv) > 3 and sys.argv[3] == '--retry':
        # redo only the tunes that failed in an earlier run of the same job file
        rows = json.load(open(sys.argv[2]))
        bad = {(r['abc'], r['X'], r['title']) for r in rows if r.get('_fail')}
        rows = [r for r in rows if not r.get('_fail')]
        def key(t):
            ts = field(t[3], 'T'); ti = re.sub(r'\s+', ' ', ts[0]).strip() if ts else 'untitled'
            return (t[0]['abc'], re.sub(r'\D', '', t[3][0][2:]) or str(t[1]), ti)
        tasks = [t for t in tasks if key(t) in bad]
    print(len(tasks), 'tunes', flush=True)
    with Pool(4, maxtasksperchild=300) as pool:
        for k, r in enumerate(pool.imap(convert, tasks, chunksize=8)):
            rows.append(r)
            if k % 500 == 0:
                print(k, flush=True)
    json.dump(rows, open(sys.argv[2], 'w'), indent=0)
    print('ok', sum(1 for r in rows if not r.get('_fail')), 'fail', sum(1 for r in rows if r.get('_fail')))


if __name__ == '__main__':
    main()
