"""Corpus profiles for three genres: the numbers the 'informed' briefs are built from."""
import sys, json, glob, statistics as st, collections, mido
sys.path.insert(0, "/home/user/mxart-repo"); import mxart
med = lambda xs: round(st.median(xs), 1) if xs else None
q = lambda xs: (round(sorted(xs)[len(xs)//10], 1), round(st.median(xs), 1), round(sorted(xs)[-1-len(xs)//10], 1)) if xs else None
out = {}
# ---- fiddle
F = json.load(open("/home/user/corpora/folk/manifest.json"))
for kind, pred in (("jig", lambda g: g.startswith(("jig", "double jig"))), ("reel", lambda g: g.startswith("reel"))):
    rows = collections.defaultdict(list); n = 0
    for r in F:
        if r["subset"] != "fiddle" or not pred(r["genre"] or "") or not r.get("loads"): continue
        d = mxart.load_any("/home/user/corpora/folk/" + r["file"])
        if not d or len(d.tracks) != 1 or d.nbars < 8: continue
        n += 1
        if n > 400: break
        ns = sorted(d.tracks[0].notes, key=lambda x: x.start); ps = [x.pitch for x in ns]; iv = [abs(b - a) for a, b in zip(ps, ps[1:])]; g = d.grid
        rhy = [tuple((x.start % g, x.dur) for x in ns if b * g <= x.start < (b + 1) * g) for b in range(d.nbars)]
        pit = [tuple((x.start % g, x.dur, x.pitch) for x in ns if b * g <= x.start < (b + 1) * g) for b in range(d.nbars)]
        rows["bars"].append(d.nbars); rows["notes_per_bar"].append(len(ns) / d.nbars); rows["range"].append(max(ps) - min(ps))
        rows["step%"].append(100 * sum(0 < i <= 2 for i in iv) / len(iv)); rows["third%"].append(100 * sum(3 <= i <= 4 for i in iv) / len(iv)); rows["leap5+%"].append(100 * sum(i >= 7 for i in iv) / len(iv)); rows["repeat%"].append(100 * sum(i == 0 for i in iv) / len(iv))
        rows["commonest_rhythm_bars%"].append(100 * collections.Counter(rhy).most_common(1)[0][1] / d.nbars)
        rows["bars_heard_before%"].append(100 * (1 - len(set(pit)) / d.nbars)); rows["last_note_len_beats"].append(ns[-1].dur / (g / d.num))
        rows["ends_on_first_or_lowest_pc"].append(100 * (ps[-1] % 12 == collections.Counter(p % 12 for p in ps).most_common(1)[0][0]))
        rows["meter"].append(f"{d.num}/{d.den}")
    out[kind] = {k: (q(v) if k != "meter" else collections.Counter(v).most_common(3)) for k, v in rows.items()}; out[kind]["n"] = n - 1
# ---- Uematsu chip
C = [r for r in json.load(open("/home/user/corpora/chiptune/manifest.json")) if r["subset"] == "uematsu" and r.get("extraction") == "chip" and "Final Fantasy" in r["game"]]
def notes_sec(path):
    m = mido.MidiFile(path); res = {}
    for tr in m.tracks:
        t = 0; on = {}; ns = []
        for msg in tr:
            t += msg.time
            if msg.type == "note_on" and msg.velocity > 0: on[msg.note] = (t, msg.velocity)
            elif msg.type in ("note_off", "note_on") and msg.note in on:
                s, v = on.pop(msg.note); ns.append((s / 44100, (t - s) / 44100, msg.note, v))
        if ns: res[tr.name] = sorted(ns)
    return res
rows = collections.defaultdict(list)
for r in C:
    T = notes_sec("/home/user/corpora/chiptune/" + r["file"])
    if not all(k in T for k in ("p1", "p2", "tr")): rows["missing_channel"].append(1); continue
    dur = max(n[0] + n[1] for v in T.values() for n in v)
    if dur < 15: continue
    rows["seconds"].append(dur)
    for k in ("p1", "p2", "tr"):
        ns = T[k]; ps = [n[2] for n in ns]; iv = [abs(b - a) for a, b in zip(ps, ps[1:])] or [0]
        rows[k + "_notes_per_sec"].append(len(ns) / dur); rows[k + "_range"].append(max(ps) - min(ps)); rows[k + "_median_pitch"].append(st.median(ps))
        rows[k + "_step%"].append(100 * sum(0 < i <= 2 for i in iv) / len(iv)); rows[k + "_octave_leap%"].append(100 * sum(i == 12 for i in iv) / len(iv)); rows[k + "_repeat%"].append(100 * sum(i == 0 for i in iv) / len(iv))
        rows[k + "_short_notes%"].append(100 * sum(n[1] < 0.13 for n in ns) / len(ns)); rows[k + "_sounding%"].append(100 * min(1, sum(n[1] for n in ns) / dur))
    p1 = T["p1"]; ivc = collections.Counter(); echo = same = 0
    for s, d_, p, v in T["p2"]:
        cur = [n for n in p1 if n[0] - 0.03 <= s < n[0] + n[1]]
        if cur:
            i = abs(cur[-1][2] - p) % 12; ivc["3rd/6th" if i in (3, 4, 8, 9) else "unison/8ve" if i == 0 else "4th/5th" if i in (5, 7) else "other"] += 1
        if any(n[2] == p and 0.06 <= s - n[0] <= 0.5 for n in p1): echo += 1
    tot = sum(ivc.values()) or 1
    for k in ("3rd/6th", "unison/8ve", "4th/5th", "other"): rows["p2_vs_p1_" + k + "%"].append(100 * ivc[k] / tot)
    rows["p2_echoes_p1%"].append(100 * echo / len(T["p2"])); rows["has_noise"].append(100 * ("no" in T))
out["uematsu_chip"] = {k: q(v) if k != "missing_channel" else len(v) for k, v in rows.items()}; out["uematsu_chip"]["n"] = len(rows["seconds"])
# ---- Satie / Debussy / Ravel piano
M = [r for r in json.load(open("/home/user/corpora/chamber/manifest.json")) if r["subset"] in ("modern_mutopia", "modern_piano") and r["composer"].split()[-1] in ("Satie", "Debussy", "Ravel") and r.get("loads")]
rows = collections.defaultdict(list); MAJ = {0, 2, 4, 5, 7, 9, 11}
for r in M:
    d = mxart.load_any("/home/user/corpora/chamber/" + r["file"])
    if not d: continue
    notes = [n for t in d.tracks if t.kind == "track" for n in t.notes]; g = d.grid; beat = g // d.num if g % d.num == 0 else 1
    snd = collections.defaultdict(list)
    for n in notes:
        for k in range(n.dur): snd[n.start + k].append(n.pitch)
    son = [snd[c] for c in range(0, d.nbars * g, beat) if snd[c]]
    rows["meter"].append(f"{d.num}/{d.den}"); rows["bars"].append(d.nbars)
    rows["beats_4plus_pitch_classes%"].append(100 * sum(len({p % 12 for p in s}) >= 4 for s in son) / len(son))
    rows["beats_no_third%"].append(100 * sum(not any((a - b) % 12 in (3, 4) for a in s for b in s) for s in son) / len(son))
    rows["beats_with_7th_or_2nd%"].append(100 * sum(any((a - b) % 12 in (1, 2, 10, 11) for a in s for b in s) for s in son) / len(son))
    pcs = collections.Counter(n.pitch % 12 for n in notes); best = max(range(12), key=lambda k: sum(c for p, c in pcs.items() if (p - k) % 12 in MAJ))
    rows["notes_outside_best_diatonic_scale%"].append(100 * sum(c for p, c in pcs.items() if (p - best) % 12 not in MAJ) / sum(pcs.values()))
    lows = [min(p for c in range(b * g, (b + 1) * g) for p in snd.get(c, [999])) for b in range(d.nbars)]; lows = [x for x in lows if x < 999]
    rows["bars_keeping_previous_bass%"].append(100 * sum(a % 12 == b % 12 for a, b in zip(lows, lows[1:])) / max(1, len(lows) - 1))
    rows["lowest_note"].append(min(n.pitch for n in notes)); rows["highest_note"].append(max(n.pitch for n in notes))
    rows["notes_per_beat"].append(len(notes) / (d.nbars * d.num))
    top = [max(snd[c]) for c in range(0, d.nbars * g, beat) if snd[c]]; iv = [abs(b - a) for a, b in zip(top, top[1:])]
    rows["top_line_step%"].append(100 * sum(0 < i <= 2 for i in iv) / len(iv)); rows["top_line_repeat%"].append(100 * sum(i == 0 for i in iv) / len(iv))
out["satie_debussy_ravel_piano"] = {k: (q(v) if k != "meter" else collections.Counter(v).most_common(4)) for k, v in rows.items()}; out["satie_debussy_ravel_piano"]["n"] = len(rows["bars"])
json.dump(out, open("profile.json", "w"), indent=1)
for k, v in out.items():
    print("==", k); [print("  ", a, b) for a, b in v.items()]
