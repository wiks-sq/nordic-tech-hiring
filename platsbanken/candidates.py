#!/usr/bin/env python3
"""Study a40e68, step 2: evidence for the hand check. candidates.py DATADIR [seed] -> DATADIR/check.txt, sample.json
Independent of the matcher's verdict: every open ad that mentions the employer (name, workplace, text, web or apply address)
plus the closest titles among all ads, whoever posted them. A person reads each block and decides."""
import json, gzip, re, sys, os, random
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), os.path.join(os.path.dirname(H), 'outreach')]
os.environ['NT_FEED'] = f'{D}/feed'; import platsbanken_check as P
m = json.load(open(f'{D}/match.json')); rows, found = m['rows'], m['found']
ads = [json.loads(l) for l in gzip.open(f'{D}/ads.jsonl.gz', 'rt')]
blob = [' '.join(str(a[k] or '') for k in ('e', 'w', 'h', 'x', 'a', 'm', 'web')).lower() for a in ads]; hw = [P.words(a['h']) for a in ads]
def keys(e):
    k = re.sub(r'\b(ab|group|sweden|sverige|labs|technologies|technology|the)\b', '', e.lower()).strip(' .,-')
    return {P.alias(e), re.escape(k), re.escape(k.replace(' ', ''))} - {''}
nf = [r for r in rows if r['id'] not in found]
pick = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 40).sample(nf, 60)
emp = {}
for e in {r['e'] for r in rows}:
    rx = re.compile(r'(?<![0-9a-zåäö])(?:%s)(?![0-9a-zåäö])' % '|'.join(keys(e))); emp[e] = [i for i, b in enumerate(blob) if rx.search(b)]
def sim(w, i): return len(w & hw[i]) / len(w | hw[i]) if w | hw[i] else 0
def line(i, w):
    a = ads[i]; return f"      {sim(w, i):.2f} | {a['h'][:80]} | {a['e'][:40]} | {a['t']} | {a['p']} | {(a['u'] or '').rsplit('/', 1)[-1]}"
out = []
for n, r in enumerate(sorted(pick, key=lambda r: r['e'].lower()), 1):
    w = P.words(r['t']) - P.words(r['e']); E = emp[r['e']]; own = sorted(E, key=lambda i: -sim(w, i))[:5]
    other = [i for i in sorted(range(len(ads)), key=lambda i: -sim(w, i))[:12] if i not in own and sim(w, i) >= .5][:3]
    out.append(f"N{n} [{r['id']}] {r['e']} | {r['t']} | {r['l']} | {r['p']} | mentions={len(E)}")
    out += [line(i, w) for i in own] + ([ '    other employers:'] + [line(i, w) for i in other] if other else [])
fo = []
for n, r in enumerate(sorted([r for r in rows if r['id'] in found], key=lambda r: r['e'].lower()), 1):
    fo.append(f"F{n} [{r['id']}] {r['e']} | {r['t']} | {r['l']} || {found[r['id']].rsplit('/', 1)[0][:150]}")
open(f'{D}/check_nf.txt', 'w').write('\n'.join(out)); open(f'{D}/check_f.txt', 'w').write('\n'.join(fo))
json.dump({'nf': [r['id'] for r in sorted(pick, key=lambda r: r['e'].lower())], 'f': [r['id'] for r in sorted([r for r in rows if r['id'] in found], key=lambda r: r['e'].lower())], 'mentions': {e: len(v) for e, v in emp.items()}}, open(f'{D}/sample.json', 'w'))
