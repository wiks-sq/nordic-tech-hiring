#!/usr/bin/env python3
"""Study a40e68, step 3: apply the hand check (hand_check_2026-12-22.json) to the matcher result -> numbers.json + CSV.
Every "found" row was read by hand (census); of the "not found" rows a random 60 were read. Run: analyze.py"""
import json, csv, os, sys, math, random, collections, datetime
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), os.path.join(os.path.dirname(H), 'outreach')]; from nordic_kinds import group
m = json.load(open(f'{H}/match_2026-12-22.json')); S = json.load(open(f'{H}/sample_2026-12-22.json')); hc = json.load(open(f'{H}/hand_check_2026-12-22.json'))
rows, found = m['rows'], m['found']; R = {r['id']: r for r in rows}
assert len(S['f']) == len(found) and len(S['nf']) == 60
wrong_found = {S['f'][int(k) - 1] for k in hc['found_wrong']}; wrong_nf = {S['nf'][int(k) - 1] for k in hc['notfound_wrong']}
ok = {i for i in found if i not in wrong_found} | wrong_nf
url = {i: v.rsplit(' | ', 1)[1] for i, v in found.items()}
for side, key in (('f', 'found_better_ad'), ('nf', 'notfound_wrong')):
    for k, v in hc[key].items(): url[S[side][int(k) - 1]] = 'https://arbetsformedlingen.se/platsbanken/annonser/' + v
checked = set(S['f']) | set(S['nf'])
def wilson(k, n, z=1.96):
    p = k / n; c = (p + z * z / 2 / n) / (1 + z * z / n); w = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n); return c - w, c + w
def cell(rs): return {'n': len(rs), 'nf': sum(r['id'] not in ok for r in rs), 'employers': len({r['e'] for r in rs})}
def split(f, order=None):
    g = collections.defaultdict(list)
    for r in rows: g[f(r)].append(r)
    return [{'name': k, **cell(g[k])} for k in (order or sorted(g, key=lambda k: -len(g[k]))) if k in g]
emp = collections.defaultdict(list)
for r in rows: emp[r['e']].append(r)
d = datetime.date.fromisoformat(m['feed_date']); age = lambda r: (d - datetime.date.fromisoformat(r['p'])).days
auto = len(rows) - len(found); lo, hi = wilson(len(wrong_nf), len(S['nf'])); T = len(rows); NF = T - len(ok)
# bootstrap over employers: how much the share moves when a few employers have many roles
rng = random.Random(40); E = list(emp.values()); bs = []
for _ in range(5000):
    pick = [r for x in (rng.choice(E) for _ in E) for r in x]; bs.append(sum(r['id'] not in ok for r in pick) / len(pick))
bs.sort(); big = sorted(emp, key=lambda e: -len(emp[e]))[:5]; rest = [r for r in rows if r['e'] not in big]
anon = len(hc['anonymous_recruiter_ads'])
out = {'date': m['feed_date'], 'ads': m['ads'], 'roles': T, 'employers': len(emp), 'auto_nf': auto, 'auto_found': len(found),
    'checked': len(checked), 'found_checked': len(found), 'found_wrong': len(wrong_found), 'nf_checked': len(S['nf']), 'nf_wrong': len(wrong_nf),
    'nf': NF, 'share': NF / T,
    'low': (auto * (1 - hi) + len(wrong_found)) / T, 'high': (auto * (1 - lo) + len(wrong_found)) / T, 'anon': anon, 'share_if_anon_are_matches': (NF - anon) / T,
    'emp_ci': [bs[125], bs[4874]], 'emp_none_found': sum(all(r['id'] not in ok for r in v) for v in E), 'emp_all_found': sum(all(r['id'] in ok for r in v) for v in E),
    'top5': {'names': big, 'roles': T - len(rest), 'share_without': cell(rest)['nf'] / len(rest)},
    'age': split(lambda r: '0-30' if age(r) <= 30 else '31-90' if age(r) <= 90 else '90+', ['0-30', '31-90', '90+']),
    'type': split(lambda r: r['g']), 'city': split(lambda r: r['l'] if r['l'] in ('Stockholm', 'Göteborg', 'Malmö') else 'other', ['Stockholm', 'Göteborg', 'Malmö', 'other']),
    'size': split(lambda r: '1' if len(emp[r['e']]) == 1 else '2-4' if len(emp[r['e']]) < 5 else '5+', ['1', '2-4', '5+'])}
json.dump(out, open(f'{H}/numbers.json', 'w'), ensure_ascii=False, indent=1)
with open(f'{H}/platsbanken-tech-sverige-2026-12-22.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['arbetsgivare', 'titel', 'ort', 'publicerad', 'rolltyp', 'finns_pa_platsbanken', 'platsbanken_annons', 'last_for_hand'])
    for r in sorted(rows, key=lambda r: (r['e'].lower(), r['t'])):
        w.writerow([r['e'], r['t'], r['l'], r['p'], r['g'], 'ja' if r['id'] in ok else 'hittades inte', url.get(r['id'], '') if r['id'] in ok else '', 'ja' if r['id'] in checked else 'nej'])
print(json.dumps(out, ensure_ascii=False))
