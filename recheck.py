#!/usr/bin/env python3
"""Exact literature-method screening of six archived 031/032 examples.
Search is heuristic; only stored symmetric graph matrices with every cut verified count.
Ordinary double-sum QMOA existence follows from pure k-uniformity.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod,gcd,isqrt
import json, random
from pathlib import Path
ROOT=Path(__file__).resolve().parent
@lru_cache(None)
def fac(n):
    d=2;f={}
    while d*d<=n:
        while n%d==0:f[d]=f.get(d,0)+1;n//=d
        d=3 if d==2 else d+2
    if n>1:f[n]=1
    return f
def divisors(n):return sorted(prod(p**a for p,a in zip(fac(n),es)) for es in product(*(range(v+1) for v in fac(n).values())))
def mobius(n):return 0 if any(e>1 for e in fac(n).values()) else (-1)**len(fac(n))
def ceil_log(p,n):
    d=0;b=1
    while b<n:b*=p;d+=1
    return d
def prime_capacity(p,e):return p if e==1 else sum(mobius(j)*p**(e//j) for j in divisors(e))//e
def c(k,M):return prod(p**(ceil_log(p,2*k)-1) for p in fac(M))
def ppowers(Q):return [p**v for p,v in fac(Q).items()]
def allowed31(k,Q,ss):
    M=prod(ss);s=min(ss)
    return Q%(M*M)==0 and all(x>=2*k for x in ppowers(Q)) and Q*Q>=M**3*c(k,M)*(1+12*((s*s+3)//4)*(M*M-M))
def allowed32(k,Q,ss):
    M=prod(ss);s=min(ss);ps=sorted(fac(M));star=prod(F(p,p-1) for p in ps[1:])
    return all(x%s==0 for x in ss) and Q%(M//s)**2==0 and all(x>=2*k for x in ppowers(Q)) and all(p**fac(Q).get(p,0)>=2*k*p for p in ps) and Q>=s*M and Q*s*s>=M*M*star and Q*Q*s*s>=M*M*(2*M-1)*c(k,M)
def ag_layer(p,ex,k):
    return 2*sum(sorted(ex,reverse=True)[:k])<=sum(ex) and all(n<=prime_capacity(p,e) for e,n in Counter(x for x in ex if x).items())
def layer_bounds(p,ex,k):
    L=sum(ex);raw=F(0);corrected=F(0);exact=F(0)
    for T in combinations(range(len(ex)),k):
        r=sum(ex[i] for i in T);c=L-r
        raw+=F(p)**(r-c-1)
        if r>c:return raw,F(1),F(1)
        corrected+=F(p**r-1,p-1)*F(p)**(-c)
        exact+=1-prod(1-F(p)**(i-c) for i in range(r))
    return raw,corrected,exact
def full_rank(mat,p):
    if not mat:return True
    piv={}
    if p==2:
        for row in mat:
            x=sum(v<<j for j,v in enumerate(row))
            while x:
                j=x.bit_length()-1
                if j not in piv:piv[j]=x;break
                x^=piv[j]
            else:return False
        return True
    for row in mat:
        a=list(row)
        for j in range(len(a)):
            x=a[j]
            if not x:continue
            if j not in piv:
                v=pow(x,-1,p);piv[j]=[y*v%p for y in a];break
            a=[(v-x*y)%p for v,y in zip(a,piv[j])]
        else:return False
    return True
def cuts(ex,k):
    blocks=[];offset=0
    for e in ex:
        blocks.append(tuple(range(offset,offset+e)));offset+=e
    rows=[]
    for T in combinations(range(len(ex)),k):
        A=tuple(j for i in T for j in blocks[i]);B=tuple(j for j in range(offset) if j not in A)
        rows.append((A,B))
    return sorted(rows,key=lambda x:(len(x[1])-len(x[0]),-len(x[0]),x))
@lru_cache(None)
def graph(p,ex,k):
    cs=cuts(ex,k);n=sum(ex);rng=random.Random(f'qmoa-coverage-round3:{p}:{ex}:{k}')
    for t in range(1,2501):
        A=[[0]*n for _ in range(n)]
        for i,j in combinations(range(n),2):A[i][j]=A[j][i]=rng.randrange(p)
        if all(full_rank([[A[i][j] for j in J] for i in I],p) for I,J in cs):
            return dict(p=p,exponents=list(ex),strength=k,attempt=t,matrix=A,cuts=len(cs))
    return None
def verify(w):
    p=w['p'];ex=w['exponents'];k=w['strength'];A=w['matrix'];n=sum(ex)
    assert len(A)==n and all(len(row)==n and all(type(x)==int and 0<=x<p for x in row) for row in A)
    assert all(A[i][i]==0 for i in range(n))
    assert all(A[i][j]==A[j][i] for i,j in combinations(range(n),2))
    assert all(full_rank([[A[i][j] for j in J] for i in I],p) for I,J in cuts(ex,k))
def ir_count(Q,ss):
    M=prod(ss);s=min(ss);g=gcd(*ss);U=Q*Q*s*s//M
    # gcd(Qg,m)=d, m=d*r; r <= floor(Q*s/M) and gcd(r,Qg/d)=1.
    count=0;duplicates=set()
    for d in divisors(Q*g):
        if d<M:continue
        for r in range(1,min(Q*s//M,U//d)+1):
            if gcd(r,Q*g//d)==1:
                m=d*r
                if M<=m<=U:duplicates.add(m)
    return len(duplicates)
EX=[(3,5904,(2,2,3)),(3,32,(2,2,2)),(3,64,(2,2,2)),(4,256,(2,2,2,4)),(4,729,(3,3,3,3)),(3,432,(2,2,6))]
def calc(k,Q,ss,store):
    M=prod(ss);s=min(ss);U=Q*Q*s*s//M;ps=sorted(set(fac(Q))|set(fac(M)))
    es=[]
    for p in ps:
        a=[fac(x).get(p,0) for x in ss];t=fac(Q).get(p,0);D=sum(a)
        es.append(range(D,2*t+2*min(a)-D+1))
    vals=sorted(prod(p**a for p,a in zip(ps,v)) for v in product(*es))
    ag=[];raw=[];corrected=[];exact=[];perlayer=[];witness=[]
    for m in vals:
        ds=(m,)+(Q,)*k+tuple(Q*z for z in ss);layers=[tuple(fac(x).get(p,0) for x in ds) for p in ps]
        if all(ag_layer(p,a,k) for p,a in zip(ps,layers)):ag.append(m)
        bs=[layer_bounds(p,a,k) for p,a in zip(ps,layers)]
        if sum(b[0] for b in bs)<1:raw.append(m)
        if sum(b[1] for b in bs)<1:corrected.append(m)
        if sum(b[2] for b in bs)<1:exact.append(m)
        if all(b[2]<1 for b in bs):perlayer.append(m)
        ww=[]
        for p,a in zip(ps,layers):
            key=f'{p}:{",".join(map(str,a))}:{k}'
            if key not in store:
                w=graph(p,a,k)
                if w:verify(w)
                store[key]=w
            ww.append(store[key])
        if all(ww):witness.append(m)
    u=sorted(set(ag)|set(perlayer)|set(witness))
    return dict(k=k,Q=Q,s_i=list(ss),M=M,U=U,interval_count=U-M+1,admissible_31=allowed31(k,Q,ss),admissible_32=allowed32(k,Q,ss),layer_balanced=vals,AG=ag,raw_v1_invalid_probability_test=raw,corrected_union=corrected,exact_failure_union=exact,each_layer_exact_union=perlayer,graph_witness=witness,verified_method_union=u,remaining_layer_balanced=sorted(set(vals)-set(u)),IrMOA_divisibility_allowed_count=ir_count(Q,ss))
def main():
    store={};cases=[]
    for k,Q,ss in EX:
        r=calc(k,Q,ss,store);cases.append(r)
        print(k,Q,ss,'hypotheses',r['admissible_31'],r['admissible_32'],'counts',[(f,len(r[f])) for f in ('layer_balanced','AG','raw_v1_invalid_probability_test','corrected_union','exact_failure_union','each_layer_exact_union','graph_witness','verified_method_union','remaining_layer_balanced')],'IrMOA may pass',r['IrMOA_divisibility_allowed_count'],flush=True)
    out=dict(cases=cases,witnesses={k:w for k,w in store.items() if w},failed_search_keys=[k for k,w in store.items() if not w])
    (ROOT/'finite-method-recheck.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
