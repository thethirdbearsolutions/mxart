import json, re, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "corpus-fetch/1.0"}
def get(u):
    time.sleep(1.0)
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read().decode("utf-8", "replace")
    except Exception as e: return "ERR " + str(e)
out = {}
for cat in sys.argv[2:]:
    d = json.loads(get("https://imslp.org/api.php?action=query&list=categorymembers&cmlimit=300&format=json&cmtitle=" + urllib.parse.quote("Category:" + cat)))
    for m in d["query"]["categorymembers"]:
        t = m["title"]
        if t.startswith("Category:"): continue
        h = get("https://imslp.org/wiki/" + urllib.parse.quote(t.replace(" ", "_")))
        hits = sorted(set(re.findall(r'[\w%().,\'-]+\.(?:mid|midi|mxl|musicxml|xml|ly|mscz|mscx|sib|mus|musx|krn|abc|cap|capx|zip)\b', h, re.I)))
        out[t] = hits
        print(t, hits, flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
