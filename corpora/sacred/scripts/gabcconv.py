#!/usr/bin/env python3
"""GregoBase SQL dump -> pitch-only chant MIDI (simple gabc reader; equal note values, lengthened at '.' and '_').
usage: gabcconv.py <root> [n_sample]"""
import re, sys, os, json, collections, mido
root = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
W = root + '/_work'; sql = open(W + '/dl/gregobase/gregobase_online.sql', encoding='utf-8', errors='replace').read()

def rows(table):
    i = 0; key = 'INSERT INTO `%s`' % table
    while True:
        i = sql.find(key, i)
        if i < 0: return
        i = sql.find('VALUES', i) + 6
        while True:
            while sql[i] in ' \r\n,': i += 1
            if sql[i] != '(': break
            i += 1; row = []; 
            while True:
                while sql[i] in ' \r\n': i += 1
                if sql[i] == "'":
                    i += 1; buf = []
                    while True:
                        c = sql[i]
                        if c == '\\': buf.append({'n': '\n', 'r': '\r', 't': '\t', '0': '\0'}.get(sql[i + 1], sql[i + 1])); i += 2
                        elif c == "'":
                            if sql[i + 1] == "'": buf.append("'"); i += 2
                            else: i += 1; break
                        else: buf.append(c); i += 1
                    row.append(''.join(buf))
                else:
                    j = i
                    while sql[j] not in ',)': j += 1
                    v = sql[i:j].strip(); row.append(None if v == 'NULL' else v); i = j
                if sql[i] == ',': i += 1; continue
                if sql[i] == ')': i += 1; break
            yield row
            if sql[i] == ';': break

DIA = [0, 2, 4, 5, 7, 9, 11]
def gabc_to_events(g):
    """returns list of (kind, midi_pitch or None, quarterLength, syllable)"""
    ev = []; cidx = None; cstep = 0; allflat = False   # staff index of clef letter, diatonic step (0=C,3=F)
    for m in re.finditer(r'([^()]*)\(([^)]*)\)', g):
        syl = re.sub(r'<[^>]*>|[{}*~]', '', m.group(1)).strip(); body = re.sub(r'\[[^\]]*\]', '', m.group(2))
        cm = re.search(r'(?<![a-z])([cf])(b?)([1-4])(?![a-z0-9])', body)
        if cm and re.fullmatch(r'\s*(z0)?[:;,`]*\s*[cf]b?[1-4]\s*[:;,`]*\s*', body):
            cidx = 3 + 2 * (int(cm.group(3)) - 1); cstep = 0 if cm.group(1) == 'c' else 3; allflat = bool(cm.group(2)); continue
        if cidx is None: continue
        flats = set(); first = True; k = 0
        while k < len(body):
            c = body[k]; nx = body[k + 1] if k + 1 < len(body) else ''
            if c.lower() in 'abcdefghijklm' and c.isalpha():
                idx = ord(c.lower()) - 97
                if nx == '+': k += 2; continue
                if nx == 'x': flats.add(idx); k += 2; continue
                if nx == 'y': flats.discard(idx); k += 2; continue
                if nx == '#': k += 2; continue
                step = cstep + (idx - cidx); p = 60 + 12 * (step // 7) + DIA[step % 7]
                if step % 7 == 6 and (allflat or idx in flats): p -= 1
                ev.append(['n', p, 0.5, syl if first else '']); first = False
            elif c == '.' and ev and ev[-1][0] == 'n': ev[-1][2] = 1.0
            elif c == '_' and ev and ev[-1][0] == 'n' and ev[-1][2] < 0.75: ev[-1][2] = 0.75
            elif c in ',;:`' and ev and ev[-1][0] == 'n':
                ev.append(['r', None, 0.5 if c in ',`' else 1.0, ''])
            elif c == 'z' and nx == '0': k += 1
            k += 1
    return ev

def write(ev, out, title):
    m = mido.MidiFile(ticks_per_beat=480); t0 = mido.MidiTrack(); t = mido.MidiTrack(); m.tracks += [t0, t]
    t0.append(mido.MetaMessage('track_name', name=title[:60].encode('latin-1', 'replace').decode('latin-1'), time=0)); t0.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(80), time=0))
    t.append(mido.MetaMessage('track_name', name='Chant', time=0)); t.append(mido.Message('program_change', program=52, time=0))
    wait = 0
    for kind, p, ql, syl in ev:
        d = int(ql * 480)
        if kind == 'r': wait += d; continue
        if syl:
            try: t.append(mido.MetaMessage('lyrics', text=syl.encode('latin-1', 'replace').decode('latin-1'), time=wait)); wait = 0
            except Exception: pass
        t.append(mido.Message('note_on', note=p, velocity=72, time=wait)); t.append(mido.Message('note_off', note=p, velocity=0, time=d)); wait = 0
    os.makedirs(os.path.dirname(out), exist_ok=True); m.save(out)

PART = {'al': 'Alleluia', 'an': 'Antiphon', 'co': 'Communion', 'gr': 'Gradual', 'hy': 'Hymn', 'in': 'Introit', 'of': 'Offertory', 're': 'Responsory',
        'tr': 'Tract', 'se': 'Sequence', 'ky': 'Kyriale', 'or': 'Ordinary', 'ps': 'Psalm', 'va': 'Varia', 'ca': 'Canticle', 'im': 'Improperia', 'rb': 'Responsorium breve', 'pr': 'Preface/Prayer', 'tp': 'Trope'}
cands = collections.defaultdict(list); tot = 0; bad = 0
for r in rows('gregobase_chants'):
    if len(r) != 18: bad += 1; continue
    (cid, cantusid, version, incipit, initial, part, mode, mode_var, transcriber, commentary, headers, gabc, gv, tv, remarks, copyrighted, dup, gver) = r[:18]
    tot += 1
    if copyrighted != '0' or dup is not None or not gabc: continue
    g = gabc
    if g.lstrip().startswith('['):
        try: g = ' '.join(x[1] for x in json.loads(g) if x[0] == 'gabc')
        except Exception: continue
    cands[part or 'va'].append((int(cid), incipit, version, mode, transcriber, g))
res = []; total = sum(len(v) for v in cands.values())
for part, lst in sorted(cands.items()):
    lst.sort(); want = max(3, round(N * len(lst) / total)); step = max(1, len(lst) // want); got = 0
    for cid, incipit, version, mode, transcriber, g in lst[::step]:
        if got >= want: break
        try: ev = gabc_to_events(g)
        except Exception: continue
        nn = sum(1 for e in ev if e[0] == 'n')
        if nn < 20: continue
        slug = re.sub(r'[^A-Za-z0-9]+', '_', incipit).strip('_')[:40]
        out = '%s/midi/chant/gregobase_%05d_%s.mid' % (root, cid, slug)
        write(ev, out, incipit); got += 1
        res.append(dict(out=out, subset='chant', title=incipit, office_part=PART.get(part, part), mode=mode, version=version, transcriber=transcriber,
                        n_notes=nn, n_parts=1, part_names=['Chant'], has_text=True, ok=True, gregobase_id=cid,
                        source='https://github.com/gregorio-project/GregoBase (gregobase_online.sql, chant id %d; https://gregobase.selapa.net/chant.php?id=%d)' % (cid, cid),
                        source_format='gabc'))
with open(W + '/res_chant.jsonl', 'w') as f:
    for r in res: f.write(json.dumps(r) + '\n')
print('rows', tot, 'unparsed', bad, 'eligible', total, 'written', len(res), collections.Counter(r['office_part'] for r in res))
