#!/usr/bin/env python3
"""Recounts the report's main numbers from roles.csv (one row per open tech role). No dependencies. python3 recount.py"""
import csv, collections, os, statistics
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.csv'), encoding='utf-8')))
D = [r for r in R if r['group'] == 'direct']; A = [r for r in R if r['group'] != 'direct']; C = collections.Counter
pct = lambda a, b: f'{100 * a / b:.1f}%'
print(len(R), 'roles:', len(D), 'direct at', len({r['company'] for r in D}), 'employers,', len(A), 'agency or consultancy', pct(len(A), len(R)))
big = {k for k, _ in C(r['company'] for r in A).most_common(5)}; rest = [r for r in A if r['company'] not in big]
print('without the five largest agencies and consultancies:', pct(len(rest), len(rest) + len(D)))
print('\ncountry: direct, agency or consultancy (a role open in two countries counts in both)')
for c in ('SE', 'NO', 'DK', 'FI'): print(' ', c, *(sum(c in r['countries'].split() for r in g) for g in (D, A)))
for col in ('area', 'role_type'):
    a = C(r[col] for r in A); print(f'\n{col}: direct, agency or consultancy')
    for k, v in C(r[col] for r in D).most_common(8): print(' ', k, v, a[k])
print('\nemployers with most direct roles:', ', '.join(f'{k} {v}' for k, v in C(r['company'] for r in D).most_common(10)))
for n, g in (('direct', D), ('agency or consultancy', A)):
    d = [int(r['days_since_published']) for r in g if r['days_since_published']]; print(n, 'median age', statistics.median(d), 'days; over 90 days', pct(sum(x > 90 for x in d), len(d)))
