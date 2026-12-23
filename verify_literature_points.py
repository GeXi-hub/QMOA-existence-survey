"""Check exact parameter transcription data and shadow arithmetic.
Does not replay the published positive IrMOA constructions.
"""
from pathlib import Path
from collections import Counter
from math import comb, prod
from fractions import Fraction
from itertools import combinations
import csv,json
ROOT=Path(__file__).resolve().parent
p=json.loads((ROOT/'literature-points.json').read_text())
cat={r['id']:r for r in json.loads((ROOT/'catalog.json').read_text())}
with (ROOT/'literature-points.csv').open(newline='',encoding='utf-8') as f:
    tab=list(csv.DictReader(f))
assert len(tab)==len(p)
assert len({(tuple(r['dimensions']),r['strength']) for r in p})==len(p)
assert Counter(r['status'] for r in p)=={'existence':144,'nonexistence':26}
assert Counter(r['strength'] for r in p if r['status']=='existence')=={2:64,3:80}
assert len({(r['strength'],len(r['dimensions'])) for r in p if r['status']=='existence'})==34
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def witness(ds,i):
    n=len(ds)
    a=[sum((Fraction(1,prod(T)) for T in combinations(ds,j)),Fraction(0)) for j in range(n//2+1)]
    assert n%2
    a=a+a[::-1]
    return sum(a[j]*sum((-1)**h*C(j,h)*C(n-j,n-i-h) for h in range(n+1)) for j in range(n+1))
for r,c in zip(p,tab):
    ds=r['dimensions']; k=r['strength']; assert ds==sorted(ds) and all(isinstance(x,int) and x>=2 for x in ds)
    assert c=={'id':r['id'],'dimensions':','.join(map(str,ds)),'strength':str(k),'status':r['status'],'evidence':r['evidence'],'shadow_index':str(r.get('shadow_index','')),'shadow_value':r.get('shadow_value','')}
    assert cat[r['id']]['parties']==str(len(ds)) and cat[r['id']]['strength']==str(k) and cat[r['id']]['origin']=='Literature'
    if r['status']=='existence':
        assert prod(ds[-k:])<=prod(ds[:-k]); assert '2104.14745v1' in cat[r['id']]['url']
    else:
        assert k==len(ds)//2 and '2006.04086v1' in cat[r['id']]['url']
        assert witness(ds,r['shadow_index'])==Fraction(r['shadow_value'])<0
print('PASS: 144 positive source tuples checked for unique dimensions and Schmidt bounds; 26 exact negative shadow witnesses replayed.')
