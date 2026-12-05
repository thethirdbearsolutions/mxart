"""Fetch chamber/concerto MIDI from the Mutopia Project for the listed composers.
Writes _work/mutopia/<Composer>/... .mid and _work/mutopia/index.json. Polite: <=2 req/s."""
import html, io, json, os, re, sys, time, urllib.request, zipfile
W = sys.argv[1]
MAIN = "AriostiOA BachCPE BachJS BaltzarT BarbellaE BendaJA BoismortierJBd BuxtehudeD CharpentierMA CorelliA CouperinF DevienneF EcclesH FriedrichII GiardiniFd GossecFJ HandelGF HasseJA HaydnFJ HaydnJM KuhnelA LeoL LoeilletJB LullyJB ManciniF MarcelloB MozartWA MuffatG PergolesiGB PezeliusJ PleyelIJ PorporaN PurcellH QuantzJJ RameauJP RollaA SchmelzerJH SpeerD TelemannGP ValentiniG VivaldiA WanhalJ CecereC CocchiG GabelloneG GervasioGB GiulianoG CaudiosoD".split()
MODERN = "SatieE DebussyC HolstGT WilliamsR FaureG".split()
CHOPIN = ["ChopinFF"]
UA = {"User-Agent": "corpus-fetch/1.0"}
def get(u):
    time.sleep(0.55)
    for k in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except Exception as e:
            err = e; time.sleep(3)
    print("FAIL", u, err, flush=True); return None
idx = []
for comp in MAIN + MODERN + CHOPIN:
    start = 0
    while True:
        b = get(f"https://www.mutopiaproject.org/cgibin/make-table.cgi?Composer={comp}&startat={start}")
        if not b: break
        h = b.decode("utf-8", "replace")
        tabs = re.findall(r'<table class="table-bordered result-table">(.*?)</table>', h, re.S)
        for t in tabs:
            tds = [html.unescape(re.sub(r"<[^>]*>", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", t, re.S)]
            mid = re.search(r'href="([^"]*(?:\.mid|-mids\.zip))"', t)
            pid = re.search(r"piece-info.cgi\?id=(\d+)", t)
            if len(tds) < 11: continue
            idx.append({"dir": comp, "title": tds[0], "by": tds[1], "opus": tds[2], "instrument": tds[4], "date": tds[5],
                        "style": tds[6], "source_edition": tds[8], "licence": tds[9], "mid_url": mid.group(1) if mid else None,
                        "id": pid.group(1) if pid else None})
        m = re.search(r'startat=(\d+)[^"]*"[^>]*>\s*Next', h)
        if len(tabs) < 10 or not m: break
        start = int(m.group(1))
    print(comp, sum(1 for x in idx if x["dir"] == comp), flush=True)
KEYB = re.compile(r"^(for )?(piano|harpsichord|organ|clavichord|keyboard|guitar|lute|harp|clavier|cembalo|pianoforte)[ ,/a-z]*$", re.I)
VOC = re.compile(r"voice|choir|chorus|sopran|alto|tenor|bass voice|satb|vocal|baritone|mezzo|ttbb|ssa", re.I)
for r in idx:
    ins = re.sub(r"^for ", "", r["instrument"])
    solo_kb = bool(KEYB.match(ins)) or bool(re.fullmatch(r"(piano|harpsichord|organ|guitar|clavichord)( and (piano|harpsichord|organ|guitar))?", ins, re.I))
    r["solo_keyboard"] = solo_kb; r["vocal"] = bool(VOC.search(ins))
    r["group"] = "modern" if r["dir"] in MODERN else "chopin" if r["dir"] in CHOPIN else "main"
    r["files"] = []
    want = r["mid_url"] and not r["vocal"] and (not solo_kb or r["group"] != "main")
    if r["group"] == "chopin" and not re.search(r"cello|trio|violin", ins, re.I): want = False   # chopin piano comes from kern
    if r["group"] == "modern" and r["dir"] in ("FaureG",) and solo_kb: want = False
    r["wanted"] = bool(want)
    if not want: continue
    d = f"{W}/{r['dir']}/{r['id']}"; os.makedirs(d, exist_ok=True)
    b = get(r["mid_url"])
    if not b: continue
    if r["mid_url"].endswith(".zip"):
        try:
            z = zipfile.ZipFile(io.BytesIO(b))
            for n in z.namelist():
                if n.lower().endswith((".mid", ".midi")):
                    p = f"{d}/{os.path.basename(n)}"; open(p, "wb").write(z.read(n)); r["files"].append(p)
        except Exception as e:
            print("badzip", r["mid_url"], e)
    else:
        p = f"{d}/{os.path.basename(r['mid_url'])}"; open(p, "wb").write(b); r["files"].append(p)
json.dump(idx, open(f"{W}/index.json", "w"), indent=1, ensure_ascii=False)
print("records", len(idx), "wanted", sum(r["wanted"] for r in idx), "files", sum(len(r["files"]) for r in idx))
