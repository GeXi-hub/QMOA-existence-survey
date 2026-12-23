#!/usr/bin/env python3
"""Replay the stored method-derived witnesses without repeating the search."""
from pathlib import Path
from itertools import combinations
from math import prod,lcm
import json
import recheck as C
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'finite-method-recheck.json').read_text())
def rank(A,p):
    if not A:return 0
    A=[list(row) for row in A];r=0
    for j in range(len(A[0])):
        s=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if s is None:continue
        A[s],A[r]=A[r],A[s]
        u=pow(A[r][j]%p,-1,p);A[r]=[x*u%p for x in A[r]]
        for i in range(r+1,len(A)):
            x=A[i][j];A[i]=[(a-x*b)%p for a,b in zip(A[i],A[r])]
        r+=1
    return r
count=0
for key,w in D['witnesses'].items():
    p,k,ex,A=w['p'],w['strength'],w['exponents'],w['matrix']
    assert key==f'{p}:{",".join(map(str,ex))}:{k}'
    n=sum(ex);assert len(A)==n and all(len(row)==n for row in A)
    assert all(A[i][i]==0 for i in range(n))
    assert all(0<=A[i][j]<p and A[i][j]==A[j][i] for i in range(n) for j in range(n))
    cuts=C.cuts(ex,k);assert len(cuts)==w['cuts']
    for T,U in cuts:assert rank([[A[i][j] for j in U] for i in T],p)==len(T);count+=1
assert len(D['witnesses'])==51 and count==3150
for x in D['cases']:
    k,Q,ss=x['k'],x['Q'],x['s_i'];M,s=prod(ss),min(ss);U=Q*Q*s*s//M
    assert x['M']==M and x['U']==U and x['interval_count']==U-M+1
    assert x['admissible_31']==C.allowed31(k,Q,ss) and x['admissible_32']==C.allowed32(k,Q,ss)
    layers=sorted(set(C.fac(Q))|set(C.fac(M)))
    for m in x['graph_witness']:
        ds=(m,)+(Q,)*k+tuple(Q*z for z in ss)
        assert all(f'{p}:{",".join(str(C.fac(d).get(p,0)) for d in ds)}:{k}' in D['witnesses'] for p in layers)
    for m in x['AG']:
        ds=(m,)+(Q,)*k+tuple(Q*z for z in ss)
        assert all(C.ag_layer(p,tuple(C.fac(d).get(p,0) for d in ds),k) for p in layers)
    assert set(x['verified_method_union'])==set(x['AG'])|set(x['graph_witness'])|set(x['each_layer_exact_union'])
    assert x['IrMOA_divisibility_allowed_count']==C.ir_count(Q,ss)
assert [len(x['verified_method_union']) for x in D['cases']]==[36,7,9,9,7,25]
assert [len(x['remaining_layer_balanced']) for x in D['cases']]==[9,0,0,0,0,0]
for ds,k,L,U in [((3,25,25,25,50),2,3750,1875),((365,)+(24,)*6,3,5045760,331776)]:
    assert lcm(*(prod(a) for a in combinations(ds,k)))==L and min(prod(b) for b in combinations(ds,len(ds)-k))==U and L>U
print('PASS: 51 stored graph matrices, 3,150 independent modular cut ranks; six finite case predicates and arithmetic checks.')
