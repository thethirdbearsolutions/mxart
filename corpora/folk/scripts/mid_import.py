#!/usr/bin/env python3
"""Import ready-made MIDI (Terry's Shanty Book from Project Gutenberg; Nottingham Music Database
MIDI from jukedeck/nottingham-dataset) into midi/<subset>/ and write rows_mid.json."""
import os, re, sys, json, glob, hashlib, shutil
import mido
sys.path.insert(0, '/home/user/mxart-repo')
import mxart
ROOT = '/home/user/corpora/folk'; W = ROOT + '/_work'
rows = []

def loads(p):
    try: return bool(mxart.load_any(p))
    except Exception: return False

def first20(p, ti):
    m = mido.MidiFile(p); out = []
    for msg in m.tracks[ti]:
        if msg.type == 'note_on' and msg.velocity > 0:
            out.append(msg.note)
            if len(out) == 20: break
    return out

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60]

# ---- Terry, The Shanty Book Part I (1921), Project Gutenberg #20774
TERRY = [("Billy Boy","windlass and capstan"),("Bound for the Rio Grande","windlass and capstan"),("Good-bye, fare ye well","windlass and capstan"),
("Johnny come down to Hilo","windlass and capstan"),("Clear the track, let the Bullgine run","windlass and capstan"),("Lowlands away","windlass and capstan"),
("Sally Brown","windlass and capstan"),("Santy Anna","windlass and capstan"),("Shenandoah","windlass and capstan"),("Stormalong John","windlass and capstan"),
("The Hog's-eye Man","windlass and capstan"),("The Wild Goose Shanty","windlass and capstan"),("We're all bound to go","windlass and capstan"),
("What shall we do with the drunken sailor?","windlass and capstan"),("Blow my bully boys","halliard"),("Blow the man down","halliard"),("Cheer'ly men","halliard"),
("Good morning, ladies all","halliard"),("Hanging Johnny","halliard"),("Hilo somebody","halliard (interchangeable)"),("Oh run, let the Bullgine run","halliard"),
("Reuben Ranzo","halliard"),("The dead horse","halliard or pumping"),("Tom's gone to Hilo","halliard"),("Whisky Johnny","halliard"),("Boney was a warrior","halliard"),
("Johnny Boker","fore-sheet"),("Haul away, Joe","fore-sheet"),("We'll haul the bowlin'","fore-sheet"),("Paddy Doyle's boots","bunt")]
d = ROOT + '/midi/shanties'; os.makedirs(d, exist_ok=True)
for f in sorted(glob.glob(W + '/terry/[0-9][0-9]*.midi')):
    n = int(os.path.basename(f)[:2]); title, typ = TERRY[n - 1]
    dst = '%s/terry_%02d_%s.mid' % (d, n, slug(title)); shutil.copy(f, dst)
    m = mido.MidiFile(dst)
    ts = [msg for msg in m.tracks[0] if msg.type == 'time_signature']
    metre = '%d/%d' % (ts[0].numerator, ts[0].denominator) if ts else ''
    rows.append(dict(file=os.path.relpath(dst, ROOT), subset='shanties', composer='trad., arr. R. R. Terry (1865-1938)', title=title, year=1921,
        genre='shanty, %s (%s)' % (typ, metre), instrumentation='voice + piano accompaniment (tracks: Voice, Piano)',
        source='https://www.gutenberg.org/ebooks/20774 (files/20774/20774-h/music/%s)' % os.path.basename(f), source_format='mid',
        licence='public domain (Project Gutenberg; Terry d. 1938, publ. 1921)', collection="R. R. Terry, The Shanty Book, Part I (Curwen, 1921)",
        metre=metre, region='British/American merchant sail', loads=loads(dst),
        note='MIDI made by Project Gutenberg transcribers from the printed edition (quantised score MIDI, not performance); melody = track "Voice"',
        _dedup=hashlib.md5(repr((slug(title), first20(dst, 1))).encode()).hexdigest()))

# ---- Nottingham Music Database (jukedeck cleaned version), MIDI with melody + chords tracks
G = dict(ashover='dance tune (Ashover collection)', hpps='hornpipe', jigs='jig', morris='morris dance', playford='country dance (Playford)',
         slip='slip jig', waltzes='waltz', xmas='carol')
for abc in sorted(glob.glob(W + '/nottingham/ABC_cleaned/*.abc')):
    base = os.path.basename(abc)[:-4]
    txt = open(abc, encoding='latin-1').read()
    tunes = re.split(r'(?m)^X:\s*', txt)[1:]
    for i, t in enumerate(tunes, 1):
        xn = re.match(r'\d+', t); xn = int(xn.group()) if xn else i
        src = None
        for cand in (xn, i):
            p = '%s/nottingham/MIDI/%s%d.mid' % (W, base, cand)
            if os.path.exists(p): src = p; break
        if not src: continue
        T = re.search(r'(?m)^T:\s*(.*)', t); title = T.group(1).strip() if T else base + str(xn)
        M = re.search(r'(?m)^M:\s*(\S+)', t); metre = M.group(1) if M else ''
        K = re.search(r'(?m)^K:\s*(\S+)', t); key = K.group(1) if K else ''
        genre = G.get(base, 'reel' if base.startswith('reels') else 'tune')
        subset = 'carols' if base == 'xmas' else 'fiddle'
        dd = ROOT + '/midi/' + subset; os.makedirs(dd, exist_ok=True)
        dst = '%s/nottingham_%s_%03d_%s.mid' % (dd, base, xn, slug(title))
        m = mido.MidiFile(src)
        names = ['Melody', 'Chords']
        for ti, tr in enumerate(m.tracks[:2]):
            tn = [msg for msg in tr if msg.type == 'track_name']
            if tn:
                if not tn[0].name.strip(): tn[0].name = names[ti]
            else:
                tr.insert(0, mido.MetaMessage('track_name', name=names[ti], time=0))
        m.save(dst)
        rows.append(dict(file=os.path.relpath(dst, ROOT), subset=subset, composer='trad.', title=title, year=None,
            genre='%s (%s)' % (genre, metre), instrumentation='melody line + chord track' if len(m.tracks) > 1 else 'melody line',
            source='https://github.com/jukedeck/nottingham-dataset (MIDI/%s; ABC_cleaned/%s.abc X:%d)' % (os.path.basename(src), base, xn),
            source_format='abc (converted to MIDI by the repo maintainers)',
            licence='GPL-3.0 for the jukedeck cleaned repo; original Nottingham Music Database (Eric Foxley): tunes traditional, collection licence unclear',
            collection='Nottingham Music Database, ' + base, metre=metre, key=key, region='England / British Isles', loads=loads(dst),
            note='track 1 melody, track 2 realised accompaniment chords from ABC chord symbols; repo MIDI used as-is except track names "Melody"/"Chords" added; "reels" files also hold other 2/4 and 4/4 tunes (polkas, marches)',
            _dedup=hashlib.md5(repr((slug(title), first20(dst, 0))).encode()).hexdigest()))
json.dump(rows, open(W + '/rows_mid.json', 'w'), indent=0)
from collections import Counter
print(Counter(r['subset'] for r in rows), Counter(r['loads'] for r in rows))
