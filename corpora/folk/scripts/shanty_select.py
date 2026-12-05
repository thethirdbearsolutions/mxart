#!/usr/bin/env python3
"""Select shanty / sailors' song ABC tunes by title or header keyword from local ABC mirrors.
Writes _work/shanty_abc/<src>.abc (one tunebook per source) + shanty_sel.json listing."""
import os, re, glob, json, sys
W = '/home/user/corpora/folk/_work'
TITLES = r"""drunken sailor|blow the man down|rio grande|shenandoah|sally brown|sant[yi] ?an+[ao]|stormalong|stormy along|hog.?s?.?eye man|haul away|haul on the bowlin|haul the bowlin|paddy doyle|boney was|reuben ranzo|\branzo\b|whiske?y johnn|hanging johnn|dead horse|gone to hilo|down to hilo|leave her,? johnn|spanish ladies|south australia|a.?roving|maid of amsterdam|rolling home|bully in the alley|john kanaka|roll the old chariot|lowlands away|golden vanit|fire down below|new york girls|banks of (the )?sacramento|sacramento|fare (ye|thee|you) well|blood red roses|cheer.?ly m[ae]n|donkey riding|one more day|bullgine|billy riley|liverpool judies|row,? bullies|heave away|all bound to go|strike the bell|randy dandy|old maui|bold riley|congo river|blow,? boys,? blow|blow,? (ye|you) winds|blow,? bullies|hundred years ago|black ?ball line|paddy lay back|maggie may\b|greenland (whale )?fisher|high barbar|wild goose shant|essequibo|shallow brown|tommy.?s gone|round the corner|huckleberry hunting|mobile bay|john cherokee|lime.?juice|homeward bound|outward bound|time for us to leave her|whip jamboree|ten thousand miles away|sailor.?s alphabet|dreadnought|johnny boker|a long time ago|san(dy|ty) anna|blow the wind southerly|hilo,? somebody|hilo,? johnn|tom.?s gone|rolling king|yeo,? heave ho|ye?o ho|pump shant|capstan|halyard|halliard|windlass|shant(y|ies)|chant(e?y|ies)\b|forebitter|eliza lee|clear the track|sally racket|haul(ing)? ?('em|them)? away|johnny come down|blow my bull|pay me my money down|lowlands low|cape cod girls|bound for the rio|away,? rio|santa an+a|plains of mexico|a-rovin|the fishes|fish of the sea|can.?t you dance the polka|good.?bye,? fare|so handy|handy,? my (girls|boys)|boston harbou?r|the sailor likes|drunken sailor|mingulay|coast of peru|bonnie ship the diamond|farewell to tarwathie|jack tar|the saucy sailor|the mermaid\b|barnacle bill|bell.?bottom"""
TR = re.compile(TITLES, re.I)
HDR = re.compile(r"shant(y|ies)|chant(e?y|ies)\b|hugill|capstan|halyard|halliard|windlass|forebitter|sea songs?|sailors?'? song|English Folk.Chanteys", re.I)
EXCL = re.compile(r"shanty ?bo(y|ys)\b|lumber|shanty town|old shanty|shanty in|shantyman.?s life|chanticleer|hornpipe|reel\b|jig\b|polka\b(?<!dance the polka)|waltz|strathspey|march\b", re.I)
srcs = {
 'dtrad': (glob.glob(W + '/music-score/abc/abc_dtrad/*.abc'), 'https://github.com/yetist/music-score (abc/abc_dtrad: Digital Tradition / Mudcat song database tunes, converted from SongWright to ABC by swtoabc)',
           'unclear (Digital Tradition folk-song database; traditional tunes, transcriptions unlicensed; repo has no licence)'),
 'folkinfo': (glob.glob(W + '/abc2book/abcresources/folkinfo/*.abc'), 'https://github.com/syntithenai/abc2book (abcresources/folkinfo: mirror of folkinfo.org song database ABC)',
           'unclear (folkinfo.org user transcriptions from printed collections; traditional songs)'),
 'jc': (glob.glob(W + '/abc2book/abcresources/jc/*.abc') + glob.glob(W + '/abc2book/abcresources/jc_regional/*.abc') + glob.glob(W + '/abc2book/abcresources/misc/*.abc'),
           "https://github.com/syntithenai/abc2book (abcresources/jc: mirror of John Chambers' ABC collection, trillian.mit.edu/~jc/music/abc)",
           'unclear (traditional tunes; ABC transcriptions by various contributors, no stated licence)'),
}
sel = []
os.makedirs(W + '/shanty_abc', exist_ok=True)
for name, (files, source, lic) in srcs.items():
    out = []
    for f in sorted(files):
        txt = open(f, encoding='utf-8', errors='replace').read()
        for t in re.split(r'(?m)^(?=X:)', txt):
            if 'K:' not in t: continue
            head = t.split('\nK:')[0]
            titles = re.findall(r'(?m)^T:\s*(.*)', head)
            if not titles: continue
            tt = ' / '.join(titles)
            why = None
            if TR.search(tt): why = 'title'
            elif HDR.search(head): why = 'header'
            if not why: continue
            if EXCL.search(tt) or re.search(r'(?m)^R:\s*(reel|jig|hornpipe|polka|waltz|march|strathspey|slide|slip)', head, re.I): continue
            n = len(out) + 1
            t = re.sub(r'(?m)^X:.*$', 'X:%d' % n, t.strip(), count=1)
            # '-' used as slur by swtoabc output (D-E) is a tie in ABC; harmless for pitch content
            out.append(t + '\n')
            hm = HDR.search(head)
            sel.append(dict(src=name, n=n, title=titles[0].strip(), why=why, file=os.path.basename(f), kw=(hm.group(0) if hm else '')))
    open('%s/shanty_abc/%s.abc' % (W, name), 'w').write('\n\n'.join(out))
    print(name, len(out))
# drop keyword noise from the big John Chambers mirror (dance tunes that merely mention a shanty in their notes)
NO = re.compile(r"Rupert|Woodman|High Caul|Kenlock|Hart's|Tom and Jerry|Falls|Breakdown|Cousin|World Around|Retreat|Sample tune|Delight|Bridge,|Oran Na|Kaperfahrt", re.I)
for s in srcs:
    p = W + '/shanty_abc/%s.abc' % s
    ts = [t for t in re.split(r'(?m)^(?=X:)', open(p).read()) if t.strip()]
    keep = [t for t in ts if not NO.search((re.search(r'(?m)^T:(.*)', t) or [0, ''])[1])]
    open(p, 'w').write('\n\n'.join(k.strip() + '\n' for k in keep))
    print(s, 'after noise filter', len(keep))
# brewingcode/shanties: one ABC per .txt; drop the non-maritime novelty items
out = []
for i, f in enumerate(sorted(glob.glob(W + '/shanties_brewingcode/songs/*.txt')), 1):
    t = open(f, encoding='utf-8', errors='replace').read().strip()
    if re.search(r'(?mi)^T:.*(witcher|song of storms|merry|mario|deck the hall|row.*boat)', t): continue
    t = re.sub(r'(?m)^X:.*$', 'X:%d' % i, t, count=1) if re.search(r'(?m)^X:', t) else 'X:%d\n' % i + t
    out.append('\n'.join(l for l in t.split('\n') if l.strip()) + '\n')   # blank lines would end the tune
open(W + '/shanty_abc/brewingcode.abc', 'w').write('\n\n'.join(out)); print('brewingcode', len(out))
json.dump(dict(sel=sel, meta={k: (v[1], v[2]) for k, v in srcs.items()}), open(W + '/shanty_sel.json', 'w'), indent=0)
