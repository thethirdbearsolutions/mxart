#!/usr/bin/env python3
"""Generic music21 -> MIDI converter. usage: m21conv.py jobs.json results.jsonl [nproc]
jobs: list of {"src":..., "out":..., "format": optional music21 format, ...extra meta passed through}
result adds: ok, n_parts, part_names, has_text, n_notes, error, m21 metadata (title/composer)."""
import sys, json, os, signal, multiprocessing as mp

def work(job):
    import music21
    from music21 import converter, note, stream
    res = dict(job)
    def bail(*a): raise TimeoutError('timeout')
    signal.signal(signal.SIGALRM, bail); signal.alarm(job.get('timeout', 240))
    try:
        kw = {}
        if job.get('format'): kw['format'] = job['format']
        src = job['src']
        if job.get('fix_transpose'):
            # these MusicXML exports have <transpose> without <diatonic>, which music21 cannot read; drop the element
            import zipfile, re, tempfile
            z = zipfile.ZipFile(src); inner = [n for n in z.namelist() if not n.startswith('META-INF') and n.lower().endswith(('.xml', '.musicxml'))][0]
            x = z.read(inner).decode('utf-8', 'replace')
            x = re.sub(r'<transpose>.*?</transpose>', '', x, flags=re.S)   # every part (even bass) carries octave-change -1; keep written pitch
            tf = tempfile.NamedTemporaryFile('w', suffix='.musicxml', delete=False, encoding='utf-8'); tf.write(x); tf.close(); src = tf.name
        s = converter.parse(src, forceSource=True, **kw)
        if src != job['src']: os.unlink(src)
        if isinstance(s, stream.Opus):
            s = s.scores[job.get('opus_index', 0)]
        if not s.parts:
            sc = stream.Score(); p = stream.Part(); 
            for e in s: p.append(e)
            sc.insert(0, p); s = sc
        names = []
        for i, p in enumerate(s.parts):
            nm = p.partName or (p.getInstrument(returnDefault=False).instrumentName if p.getInstrument(returnDefault=False) else None) or p.id
            nm = str(nm) if nm and not str(nm).isdigit() else 'Part %d' % (i + 1)
            if not p.partName: p.partName = nm
            names.append(nm)
        pn = job.get('part_names')
        if pn and len(pn) == len(s.parts):
            for p, nm in zip(s.parts, pn): p.partName = nm
            names = list(pn)
        ns = list(s.recurse().notes)
        res['n_parts'] = len(s.parts); res['part_names'] = names
        res['n_notes'] = len(ns)
        res['has_text'] = any(n.lyric for n in ns)
        md = s.metadata
        if md is not None:
            res['m21_title'] = md.title; res['m21_composer'] = md.composer
            for k in ('parentTitle', 'movementName', 'date', 'opusNumber'):
                try:
                    v = getattr(md, k, None)
                    if v: res['m21_' + k] = str(v)
                except Exception: pass
        if not ns: raise ValueError('no notes')
        os.makedirs(os.path.dirname(job['out']), exist_ok=True)
        try:
            s.write('midi', fp=job['out'])
        except Exception as e:
            if 'repeat' not in str(e).lower(): raise
            from music21 import bar, repeat
            for el in list(s.recurse().getElementsByClass((bar.Repeat, repeat.RepeatExpression))):
                el.activeSite.remove(el)
            s.write('midi', fp=job['out']); res['conv_note'] = 'badly formed repeats in source: repeat marks dropped, music written once through'
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from tracknames import set_track_names
            if not set_track_names(job['out'], names): res['conv_note'] = (res.get('conv_note', '') + ' track names not rewritten (track/part count mismatch)').strip()
        except Exception as e: res['conv_note'] = 'track rename failed: %s' % e
        res['ok'] = True
    except BaseException as e:
        res['ok'] = False; res['error'] = '%s: %s' % (type(e).__name__, str(e)[:200])
    finally:
        signal.alarm(0)
    return res

if __name__ == '__main__':
    jobs = json.load(open(sys.argv[1])); n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    with mp.Pool(n, maxtasksperchild=40) as pool, open(sys.argv[2], 'w') as out:
        for r in pool.imap_unordered(work, jobs, chunksize=2):
            out.write(json.dumps(r) + '\n'); out.flush()
