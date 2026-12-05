"""music21 names MIDI tracks after the instrument ('Voice', 'Soprano'), not the part name. Rewrite them."""
import mido
def set_track_names(path, names):
    m = mido.MidiFile(path)
    tr = m.tracks[1:] if len(m.tracks) == len(names) + 1 else (m.tracks if len(m.tracks) == len(names) else None)
    if tr is None: return False
    for t, nm in zip(tr, names):
        for x in [x for x in t if x.type in ('track_name', 'instrument_name')]:
            i = t.index(x)
            if i + 1 < len(t): t[i + 1].time += x.time
            t.remove(x)
        t.insert(0, mido.MetaMessage('track_name', name=str(nm).encode('latin-1', 'replace').decode('latin-1'), time=0))
    m.save(path); return True
if __name__ == '__main__':   # post-pass over existing result files: tracknames.py res_a.jsonl res_b.jsonl ...
    import sys, json, os
    ok = bad = 0
    for rf in sys.argv[1:]:
        for line in open(rf):
            r = json.loads(line)
            if r.get('ok') and r.get('part_names') and os.path.exists(r['out']):
                if set_track_names(r['out'], r['part_names']): ok += 1
                else: bad += 1; print('track/part mismatch', r['out'])
    print('renamed', ok, 'mismatch', bad)
