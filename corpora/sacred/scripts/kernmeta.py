"""Helpers to read reference records / spine names from a Humdrum kern file."""
import re
def kern_info(path):
    refs = {}; names = None; excl = None; has_text = False; local = None
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.rstrip('\n')
        if line.startswith('!!!'):
            m = re.match(r'!!!([^:]+):\s*(.*)', line)
            if m: refs.setdefault(m.group(1), m.group(2))
        elif line.startswith('**'):
            if excl is None:
                excl = line.split('\t'); has_text = any(x in ('**text', '**silbe') for x in excl)
        elif excl and names is None and '*I"' in line:
            t = line.split('\t')
            if len(t) == len(excl):
                names = [x[3:] if x.startswith('*I"') else None for x, e in zip(t, excl) if e == '**kern']
        elif excl and local is None and line.startswith('!') and not line.startswith('!!'):
            t = line.split('\t')
            if len(t) == len(excl): local = [x[1:].strip() or None for x, e in zip(t, excl) if e == '**kern']
    names = names or local
    if names and all(names): names = names[::-1]   # music21 orders parts right-to-left (top voice first)
    else: names = None
    return refs, names, has_text
