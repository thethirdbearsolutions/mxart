import json, re
T = open("/home/user/listen5/page_template.html").read()
key = json.load(open("KEY_private.json"))
B = {
 "tunes": dict(n="5a", title="Fiddle Tunes Bench", h1="Listening Bench 5a: Fiddle Tunes", genre="a traditional jig or reel",
   lede="Twelve fiddle tunes, jigs and reels, 16 bars each: one time through the first strain and one through the second. Some come from printed nineteenth-century collections; the rest were written by a model. The order is shuffled.",
   know="How well do you know Irish and American fiddle tunes?", opts="Play them|Listen often|Know a few|Hardly at all"),
 "uematsu": dict(n="5b", title="Chip Music Bench", h1="Listening Bench 5b: Uematsu on the NES", genre="Uematsu's NES-era Final Fantasy music",
   lede="Twelve short pieces for the three pitched channels of the NES sound chip: two square waves and a triangle bass, no drums. Some are openings of tracks Nobuo Uematsu wrote for the first three Final Fantasy games; the rest were written by a model in that style. The order is shuffled, and every clip goes through the same simple synthesiser.",
   know="How well do you know the music of Final Fantasy I to III?", opts="Know it well|Played the games once|Know later Final Fantasy only|Hardly at all"),
 "tonepoem": dict(n="5c", title="Piano Miniatures Bench", h1="Listening Bench 5c: Satie, Debussy, Ravel", genre="a piano miniature by Satie, Debussy or Ravel",
   lede="Twelve piano clips of about 25 seconds. Some are the openings of pieces by Satie, Debussy or Ravel; the rest were written by a model in that style. The order is shuffled. Every clip is played by the same plain synthesiser with no pedal and no dynamics, so judge the notes, not the playing.",
   know="How well do you know the piano music of Satie, Debussy and Ravel?", opts="Play it|Listen often|Know the famous pieces|Hardly at all"),
}
for b, c in B.items():
    trials = [dict(id=k, sec=v.get("seconds") or (17 if v["genre"] == "jig" else 20.2)) for k, v in key[b].items()]
    s = T.replace("__TRIALS__", json.dumps(trials)).replace("clb4-", f"clb{c['n']}-")
    s = s.replace("<title>Listening Bench Round 4</title>", f"<title>{c['title']}</title>")
    s = re.sub(r"<h1>.*?</h1>\s*<p>.*?</p>\s*<p class=\"dim\">.*?</p>", f"<h1>{c['h1']}</h1>\n    <p>{c['lede']}</p>\n    <p class=\"dim\">What I expect you to say is already written down and pushed to the repo.</p>", s, flags=re.S)
    s = re.sub(r"<ol class=\"how\">.*?</ol>", """<ol class="how">
    <li>Press <b>Play</b> to hear a clip from the top. Tap the ruler to jump.</li>
    <li>Say whether a person or a model wrote it, rate it, and say whether it fits the genre. Guessing is fine.</li>
    <li>If you recognise the piece, say so: that answer is then about memory, and I will score it apart. Everything saves as you go.</li>
  </ol>""", s, flags=re.S)
    s = s.replace('aria-label="Groups"', 'aria-label="Clips"')
    s = re.sub(r"<fieldset><legend>How well do you know shape-note.*?</fieldset>", f"<fieldset><legend>{c['know']}</legend><div class=\"chips\" data-q=\"know\" data-opts=\"{c['opts']}\"></div></fieldset>", s)
    s = s.replace("<h2>After the groups</h2>", "<h2>After the clips</h2>")
    s = re.sub(r"<fieldset><legend>What told the settings apart.*?</fieldset>", '<fieldset><legend>How sure were you, overall, about person or model?</legend><div class="chips" data-q="sure" data-opts="Sure on most|Sure on some|Mostly guessing"></div></fieldset>', s)
    s = s.replace("Was there a kind of setting you kept liking, or kept disliking? Describe its sound.", "What gave the model pieces away, when something did?")
    s = s.replace('const L=["a","b","c","d"];', 'const L=["a"];').replace('const REQUIRED=["trad_a","trad_b","trad_c","trad_d","most","least"];', 'const REQUIRED=["who","rating","fits","known"];')
    s = s.replace("<h2>Group ${n}</h2><span class=\"meta\">${t.bars} bars in ${t.beats}/4 · about ${Math.round(t.sec)} s each</span>", "<h2>Clip ${n}</h2><span class=\"meta\">about ${Math.round(t.sec)} s</span>")
    s = s.replace('${L.map(s=>`<button class="side" data-s="${s}" id="${t.id}-play-${s}" type="button">${s.toUpperCase()} <small>play</small></button>`).join("")}', '<button class="side" data-s="a" id="${t.id}-play-a" type="button">Clip ${n} <small>play</small></button>')
    s = s.replace(".sides{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}", ".sides{display:grid;grid-template-columns:1fr;gap:8px}").replace("@media (max-width:520px){.sides{grid-template-columns:1fr 1fr}}", "")
    q0 = s.index("  <fieldset><legend>Which tradition does each clip"); q1 = s.index("<fieldset><legend>Notes</legend>", q0)
    s = s[:q0] + f"""  <fieldset><legend>Who wrote it?</legend><div class="chips" data-q="who" data-opts="A person|A model|Can't tell"></div></fieldset>
  <fieldset><legend>How good is it? (1 poor, 5 excellent)</legend><div class="chips" data-q="rating" data-opts="1|2|3|4|5"></div></fieldset>
  <fieldset><legend>Does it sound like {c['genre']}?</legend><div class="chips" data-q="fits" data-opts="Yes|Partly|No"></div></fieldset>
  <fieldset><legend>Do you recognise the piece?</legend><div class="chips" data-q="known" data-opts="Yes|No"></div></fieldset>
  """ + s[q1:]
    s = s.replace('placeholder="Which clip, what you heard, and where"', 'placeholder="What you heard, and where"')
    s = s.replace("new Audio(`audio/${t.id}${s}.mp3`)", "new Audio(`audio/${t.id}.mp3`)")
    open(f"{b}/index.html" if False else f"page-{b}.html", "w").write(s)
    print(b, len(s), "__" in s, len(trials))
