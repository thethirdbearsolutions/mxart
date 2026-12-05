import json, collections, statistics as st
R = [json.loads(l) for l in open("rates.jsonl")]
print(len(R), "records;", sum("err" in r for r in R), "errors", collections.Counter(r.get("err") for r in R if "err" in r))
def grp(r):
    s, sub = r["set"], r["subset"] or ""
    if s == "sacred":
        if sub == "renaissance": return "sacred/" + ("palestrina" if "palestrina" in r["file"].lower() or not r["file"].split("/")[-1].startswith("jrp_") else "josquin+others")
        if sub == "shapenote": return "sacred/shapenote"
        return "sacred/" + sub
    if s == "chamber":
        if sub.startswith("negative"): return "chamber/NEGATIVE"
        if sub.startswith("modern"): return "chamber/modern"
        if sub == "chopin": return "chamber/chopin"
        return "chamber/" + (r["genre"] or "?")
    if s == "dance":
        return "dance/" + ("playford" if "playford" in sub else "lute" if "gerbode" in sub else "bach+couperin+mutopia")
    if s == "chiptune": return "chiptune/" + (r.get("extraction") or "?") + ("/uematsu" if sub == "uematsu" else "")
    return "folk/" + sub
G = collections.defaultdict(list)
for r in R:
    if "err" not in r: G[grp(r)].append(r)
med = lambda xs: st.median(xs) if xs else float("nan")
print(f"{'group':34s} {'n':>5s} | {'LEAP%':>5s} {'MONO%':>5s} | {'4pt n':>5s} {'P5/k':>5s} {'P8/k':>5s} {'P5 pcs%':>7s} {'lowoff%':>7s} | {'hollow':>6s} {'>16%':>5s} {'final%':>6s} | {'off':>5s} {'step':>5s}")
for g in sorted(G):
    rs = G[g]; n = len(rs)
    pw = [r for r in rs if r.get("moves", 0) > 0 and (r.get("n_parts") in (None, 4) and r["tracks"] == 4)]
    mv = sum(r["moves"] for r in pw) or 1
    ch = [r for r in rs if r["tracks"] >= 3 and "hollow" in r]
    print(f"{g:34s} {n:5d} | {100*sum(r['W_LEAP']>0 for r in rs)/n:5.1f} {100*sum(r['W_MONOTONE']>0 for r in rs)/n:5.1f} | {len(pw):5d} {1000*sum(r['p5'] for r in pw)/mv:5.1f} {1000*sum(r['p8'] for r in pw)/mv:5.1f} {100*sum(r['p5']>0 for r in pw)/max(1,len(pw)):7.1f} {100*sum(r['low_off'] for r in pw)/max(1,sum(r['low_n'] for r in pw)):7.1f} | "
          f"{med([r['hollow'] for r in ch]):6.1f} {100*sum(r['hollow']>=16 for r in ch)/max(1,len(ch)):5.1f} {100*sum(r['final']==100 for r in ch)/max(1,len(ch)):6.1f} | {med([r['offbeat'] for r in rs if 'offbeat' in r]):5.1f} {med([r['steps'] for r in rs if 'steps' in r]):5.1f}")
