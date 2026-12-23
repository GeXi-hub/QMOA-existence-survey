"""Scoped literature checks: dimension transcription, necessary array bounds,
exact shadow arithmetic, and corrected random cross-block rank-failure bound.
Does not reproduce every prior positive construction or audit global priority.
"""
from pathlib import Path
from collections import Counter, defaultdict
from math import comb, prod
from fractions import Fraction
from itertools import combinations
import csv,json

ROOT=Path(__file__).resolve().parent
points=json.loads((ROOT/'literature-points.json').read_text())
cat={r['id']:r for r in json.loads((ROOT/'catalog.json').read_text())}
with (ROOT/'literature-points.csv').open(newline='',encoding='utf-8') as f:tab=list(csv.DictReader(f))
assert len(tab)==len(points)
bykey={(r['strength'],tuple(r['dimensions'])):r for r in points}
assert len(bykey)==len(points)
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def witness(ds,i):
    n=len(ds)
    a=[sum((Fraction(1,prod(T)) for T in combinations(ds,j)),Fraction(0)) for j in range(n//2+1)]
    assert n%2
    a=a+a[::-1]
    return sum(a[j]*sum((-1)**h*C(j,h)*C(n-j,n-i-h) for h in range(n+1)) for j in range(n+1))
def prime_factors(d):
    a={};p=2
    while p*p<=d:
        while d%p==0:a[p]=a.get(p,0)+1;d//=p
        p+=1
    if d>1:a[d]=a.get(d,0)+1
    return a
def union_bound(ds,k):
    fac=[prime_factors(d) for d in ds]
    primes=set().union(*(set(f) for f in fac));out=Fraction(0)
    for p in primes:
        vals=[f.get(p,0) for f in fac];total=sum(vals)
        for A in combinations(range(len(ds)),k):
            r=sum(vals[i] for i in A);c=total-r
            assert r<=c
            out+=Fraction(p**r-1,(p-1)*p**c)
    return out
def necessary(ds,run):
    assert all(run%(a*b)==0 for a,b in combinations(ds,2))
    assert 1+sum(d-1 for d in ds)<=run
    assert prod(ds[:-2])>=run
    assert prod(ds[-2:])<=prod(ds[:-2])
table2=[]; negative=[]; probabilistic=[]
for r,c in zip(points,tab):
    ds=r['dimensions'];k=r['strength']
    assert ds==sorted(ds) and all(isinstance(x,int) and x>=2 for x in ds)
    expected=dict(id=r['id'],dimensions=','.join(map(str,ds)),strength=str(k),status=r['status'],evidence=r['evidence'],shadow_index=str(r.get('shadow_index','')),shadow_value=r.get('shadow_value',''),pang_tables=','.join(map(str,r.get('pang_tables',[]))),oa_runs=','.join(map(str,r.get('oa_runs',[]))),union_bound=r.get('union_bound',''))
    for key in ['family_id','source_pages','split_counts','source_run','source_occurrences','split_count','parent_factors']:
        value=r.get(key,'');expected[key]=','.join(map(str,value)) if isinstance(value,list) else str(value)
    assert c==expected
    if 'family_id' in r:
        row=cat[r['family_id']]
        assert row['origin']=='Literature' and row['parties']=='General' and row['strength'] in ('General k',str(k))
        assert r['status']=='existence' and prod(ds[-k:])<=prod(ds[:-k])
        continue
    row=cat[r['id']];assert row['parties']==str(len(ds)) and row['strength']==str(k) and row['origin']=='Literature'
    if r['status']=='existence':
        assert prod(ds[-k:])<=prod(ds[:-k])
        if 'Appendix C Table 2' in row['source']:table2.append(r)
        if 'oa_runs' in r:
            assert k==2 and '2104.14745v1' in row['url']
            for run in r['oa_runs']:necessary(ds,run)
        if 'union_bound' in r:
            assert '2305.12769v1' in row['url']
            u=union_bound(ds,k)
            assert u==Fraction(r['union_bound'])<1
            probabilistic.append(r)
    elif r['status']=='nonexistence':
        assert k==len(ds)//2 and '2006.04086v1' in row['url']
        assert witness(ds,r['shadow_index'])==Fraction(r['shadow_value'])<0
        negative.append(r)
    else:raise ValueError('Unknown point evidence status')
assert len(table2)==144 and Counter(r['strength'] for r in table2)=={2:64,3:80}
assert len(negative)==26
assert len(probabilistic)==5
# Reconcile all expanded table rows and explicitly distinguish the conflicting row.
rows=json.loads((ROOT/'pang-2021-tables345-audit.json').read_text())
runs={3:24,4:36,5:72}; keys=defaultdict(set); conflicts=[]
counts=Counter()
for row in rows:
    t=row['table'];counts[t]+=len(row['numeric'])
    if row['mismatch']:
        conflicts.append(row);assert t==4 and row['line']==710
        assert any(any(36%(a*b) for a,b in combinations(ds,2)) for ds in row['explicit'])
        for ds in row['numeric']:
            necessary(ds,36)
            rec=bykey[2,tuple(ds)]
            assert rec['evidence']=='source-method derivation; corrected table conflict'
        continue
    assert all(x in row['numeric'] for x in row['explicit'])
    for ds in row['numeric']:
        necessary(ds,runs[t]); keys[2,tuple(ds)].add(t)
assert counts=={3:41,4:157,5:352}
assert len(conflicts)==1 and len(conflicts[0]['numeric'])==7
assert len(keys)==519
assert sum(1 for k in keys if 'Appendix C Table 2' in cat[bykey[k]['id']]['source'])==9
for k,ts in keys.items():
    r=bykey[k];assert r['pang_tables']==sorted(ts) and r['oa_runs']==[runs[t] for t in sorted(ts)]
print(f'PASS: {len(points)} unique exact parameter entries; Pang table 2: 144; tables 3–5: 543 consistent raw entries, 519 distinct, 9 already indexed; 7 separately derived corrected tuples.')
print('PASS: 26 negative shadow witnesses; 5 exact corrected rank-failure union bounds < 1. No claim of replaying all positive source constructions.')

import runpy
runpy.run_path(str(ROOT/'verify_high_strength.py'),run_name='__main__')
import sys
sys.path.insert(0,str(ROOT))
runpy.run_path(str(ROOT/'verify_manual_coverage.py'),run_name='__main__')
