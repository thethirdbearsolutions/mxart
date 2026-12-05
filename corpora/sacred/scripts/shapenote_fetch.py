#!/usr/bin/env python3
"""Download shape-note MusicXML transcriptions listed on https://shapenote.net/music.htm (at most ~2 req/s, sequential),
in priority order of section. usage: shapenote_fetch.py <root> [max_files]"""
import re, os, sys, json, time, html, urllib.request, urllib.parse
root = sys.argv[1]; W = root + '/_work/dl/shapenote_net'; os.makedirs(W + '/mxl', exist_ok=True)
MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
UA = {'User-Agent': 'generic-client'}
idx = W + '/music.htm'
if not os.path.exists(idx):
    open(idx, 'wb').write(urllib.request.urlopen(urllib.request.Request('https://shapenote.net/music.htm', headers=UA), timeout=60).read())
h = open(idx, errors='replace').read()
secs = [(m.start(), m.group(1)) for m in re.finditer(r'<a\s+(?:name|id)="([^"]+)"', h, re.I)]
ORDER = ['southern-harmony', 'denson', 'harmonia-sacra', 'new-harp', 'jlwhite', 'christian-harmony-10', 'christian-harmony-al',
         'christian-harmony-nc', 'cooper', 'west_gallery', 'carols', 'misc', 'sh2025', 'new']
items = []; seen = set()
for m in re.finditer(r'href="([^"]*\.mxl)"', h, re.I):
    sec = [s for p, s in secs if p < m.start()][-1]
    # title = text of the line/row before the "[music:" block
    pre = h[max(0, m.start() - 1500):m.start()]
    pre = pre[pre.rfind('[music'):] if '[music' in pre else pre
    row = h[max(0, m.start() - 1500):m.start()]
    row = row[:row.rfind('[music')] if '[music' in row else row
    t = html.unescape(re.sub(r'<[^>]*>', ' ', row)); t = [x.strip() for x in t.split('\n') if x.strip()]
    title = re.sub(r'\s+', ' ', t[-1]) if t else ''
    title = title.split(']')[-1].strip()
    if m.group(1) in seen: continue
    seen.add(m.group(1)); items.append(dict(href=m.group(1), section=sec, title=title))
items.sort(key=lambda x: ORDER.index(x['section']) if x['section'] in ORDER else 99)
json.dump(items, open(W + '/index.json', 'w'), indent=0)
n = 0
for it in items:
    dst = W + '/mxl/' + os.path.basename(it['href'])
    if os.path.exists(dst) and os.path.getsize(dst) > 0: continue
    if n >= MAX: break
    try:
        url = 'https://shapenote.net/' + urllib.parse.quote(it['href'])
        data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        open(dst, 'wb').write(data)
    except Exception as e:
        print('FAIL', it['href'], e, flush=True)
    n += 1; time.sleep(0.2)
