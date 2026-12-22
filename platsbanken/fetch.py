#!/usr/bin/env python3
"""Study a40e68, step 1: one frozen snapshot. fetch.py DATADIR -> DATADIR/{rows,ads,match}.json
rows = open Swedish direct-employer tech roles (nordic.collect on DATADIR/feed), ads = every open Platsbanken ad (compact)."""
import json, os, sys, urllib.request, datetime
D = sys.argv[1]; os.environ['NT_FEED'] = f'{D}/feed'
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), os.path.join(os.path.dirname(H), 'outreach')]
import nordic, platsbanken_check as P
d, rows, _ = nordic.collect(); rows = [r for r in rows if r['c'] == 'SE']
feed, found = P.matcher(rows); n = 0; c = lambda s: ' '.join(str(s or '').split())
with urllib.request.urlopen(urllib.request.Request(P.SNAP, headers={'Accept': 'application/jsonl', 'User-Agent': 'nordic-roles-check'}), timeout=180) as f, open(f'{D}/ads.jsonl', 'w') as out:
    for line in f:
        a = json.loads(line)
        if a.get('removed'): continue
        n += 1; feed(a); e = a.get('employer') or {}; w = a.get('workplace_address') or {}; ap = a.get('application_details') or {}
        out.write(json.dumps({'u': a.get('webpage_url'), 'e': c(e.get('name')), 'w': c(e.get('workplace')), 'o': e.get('organization_number'), 'h': c(a.get('headline')), 't': w.get('municipality'),
            'p': (a.get('publication_date') or '')[:10], 'a': ap.get('url'), 'm': ap.get('email'), 'web': e.get('url'), 'x': c((a.get('description') or {}).get('text'))[:6000]}, ensure_ascii=False) + '\n')
total = json.load(urllib.request.urlopen(P.TOTAL, timeout=30))['total']['value']
if n < 0.9 * total: sys.exit(f'only {n} of {total}')
json.dump({'feed_date': d, 'snapshot': datetime.datetime.now().isoformat(timespec='minutes'), 'ads': n, 'rows': rows, 'found': found}, open(f'{D}/match.json', 'w'), ensure_ascii=False)
print(d, n, 'ads;', len(rows), 'roles,', len(rows) - len(found), 'not found,', len({r['e'] for r in rows}), 'employers')
