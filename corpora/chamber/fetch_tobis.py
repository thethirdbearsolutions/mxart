"""Fetch J.S. Bach chamber-music MIDI (and a look at Telemann) from tobis-notenarchiv.de (CC BY-NC-SA 4.0). ~1 request/s."""
import html, json, os, re, sys, time, urllib.request
W = sys.argv[1]; os.makedirs(W, exist_ok=True); UA = {"User-Agent": "corpus-fetch/1.0"}
def get(u):
    time.sleep(0.8)
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
    except Exception as e: print("FAIL", u, e); return None
B = "https://tobis-notenarchiv.de/wp/bach-archiv/instrumentalwerke/kammermusik/"
pages = {"sonaten-fuer-violine-und-klavier/": ("solo_sonata", "violin, harpsichord"), "sonaten-fuer-querfloete-und-klavier/": ("solo_sonata", "flute, harpsichord/bc"),
         "sonaten-fuer-gambe-und-klavier/": ("solo_sonata", "viola da gamba, harpsichord"), "sonaten-fuer-zwei-instrumente-und-klavier/": ("trio_sonata", "2 instruments, bc"),
         "sonate-fuer-floete-allein/": ("solo_sonata", "flute alone")}
idx = []
for p, (g, ins) in pages.items():
    b = get(B + p)
    if not b: continue
    h = b.decode("utf-8", "replace")
    for u in sorted(set(re.findall(r'href="(https://www\.tobis-notenarchiv\.de/bach/[^"]*\.mid)"', h))):
        d = get(u)
        if not d or d[:4] != b"MThd": print("not midi", u); continue
        f = f"{W}/{os.path.basename(u)}"; open(f, "wb").write(d)
        idx.append({"file": f, "url": u, "genre": g, "instrumentation": ins, "page": B + p}); print(u, len(d), flush=True)
json.dump(idx, open(W + "/index.json", "w"), indent=1)
