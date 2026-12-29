#!/usr/bin/env python3
"""Deterministic point/family screening. This compares statements, not proofs or priority."""
import argparse, collections, hashlib, itertools, json, math, os, re, urllib.request
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BASE='https://raw.githubusercontent.com/GeXi-hub/'
RESEARCH_URL=BASE+'QMOA-existence/main/results-live.json'
POINTS_URL=BASE+'QMOA-existence-survey/main/literature-points.json'
@lru_cache(None)
def factor(n):
    d=2; out={}
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d=3 if d==2 else d+2
    if n>1:out[n]=1
    return out
def ppowers(n):return [p**v for p,v in factor(n).items()]
def is_pp(n):return n>=2 and len(factor(n))==1
def K(q):return q*q if q>=3 and (q%2 or q%4==0 or q%6==0 or q%10==0) else q
def divs(n):return [d for d in range(1,math.isqrt(n)+1) if n%d==0]+[n//d for d in range(1,math.isqrt(n)+1) if n%d==0 and d*d!=n]
def equal_tail(ds,count):
    for q,c in collections.Counter(ds).items():
        if c>=count:
            rest=list(ds)
            for _ in range(count):rest.remove(q)
            yield q,rest
def shapes(ds,k):
    for Q,tail in equal_tail(ds,k):
        for m in set(tail):
            rem=tail.copy();rem.remove(m)
            if len(rem)==k and all(x%Q==0 and x//Q>=2 for x in rem):
                yield m,Q,sorted(x//Q for x in rem)
def match_power_tuple(ds):
    f=factor(ds[0]); g=math.gcd(*f.values()); base=math.prod(p**(e//g) for p,e in f.items())
    es=[]
    for d in ds:
        a=0
        while d%base==0:d//=base;a+=1
        if d!=1 or a<1:return False
        es.append(a)
    return sum(es[-2:])<=sum(es[:3])
@lru_cache(None)
def perm5(ds):return tuple(sorted(set(itertools.permutations(ds)))) if len(ds)==5 else ()
def aux_sufficient(g):return g>=4 and is_pp(g) # index-one OA(g²,5,g,2) by field evaluations
def batch(d,u):
    return (2,2*(u//2)**2) if u%4==2 else (1,u*u)
@lru_cache(None)
def csum():
    C={0:0,**{n:n//2 for n in range(8,33,2)},**{n:n for n in (9,11,13,15)},**{n:(n+9)//2 for n in (17,19,21,23)}}
    B={a+3*b+9*c for a,b,c in itertools.product(C,repeat=3) if C[a]+C[b]+C[c]<=16}
    S={0}
    for _ in range(4):S={a+b for a in S for b in B}
    return frozenset(S)
Q6_OLD=frozenset(8*(a+3*b+9*c) for a,b,c in itertools.product(range(5),repeat=3) if 1<=a+b+c<=4)
TERNARY_DEFICITS=frozenset({1,2,3,4,5,7,10,11,13,19})
Q6=frozenset(m for m in range(8,289) if 288-m not in TERNARY_DEFICITS)
Q15={12:set(range(6,91,3))|{8,96}|set(range(12,73,4)),18:set(range(6,163,2))|{9}|set(range(168,217,6))}
EX16={tuple(sorted(x)) for x in [(2,3,4,4,4),(3,6,8,8,8),(2,3,3,3,6),(2,8,9,12,12)]}
@lru_cache(None)
def mobius(n):
    f=factor(n)
    return 0 if any(v>1 for v in f.values()) else (-1)**len(f)
@lru_cache(None)
def irred(p,e):return sum(mobius(d)*p**(e//d) for d in divs(e))//e
def code026(ds,k):
    # Conservative valid specialization: one layer per underlying prime.
    for m in set(ds):
        tail=list(ds);tail.remove(m);primes=set().union(*(factor(x) for x in tail))
        capacity=1;ok=True
        for p in primes:
            es=sorted((factor(x).get(p,0) for x in tail),reverse=True);L=sum(es)
            if 2*sum(es[:k])>L or any(c>irred(p,e) for e,c in collections.Counter(e for e in es if e).items()):
                ok=False;break
            capacity*=p**(L-2*sum(es[:k-1]))
        if ok and 2<=m<=capacity:return True
    return False
def condition033(m,Q,ss,k):
    if k<3:return False
    pset=set().union(*(factor(x) for x in ss))
    if len(pset)!=1:return False
    p=next(iter(pset));ex=[factor(x)[p] for x in ss];D=sum(ex);a=min(ex)
    df=0
    while p**df<2*k:df+=1
    t=factor(Q).get(p,0);u=Q//p**t
    M=math.prod(ss);s=min(ss)
    if not M<=m or m*M>Q*Q*s*s:return False
    if p==2:return u==1 and t>=max(2*(D-a),(3*D-2*a+df+1)//2)
    exp=2*t-2*(D-a)-df+1
    return t>=2*(D-a) and all(x>=2*k for x in ppowers(u)) and (u*u*p**exp>=2*M-1 if exp>=0 else u*u>=(2*M-1)*p**(-exp))
def five(i,ds):
    if i==2:return match_power_tuple(ds)
    if i==11:
        a,b,c,d,e=ds;g=math.gcd(d,e);G=math.prod(math.gcd(x,g) for x in (a,b,c))
        return (c<d and math.prod(ds)<=G*G)
    if i==16:return ds in EX16
    if i==17:return ds==(3,3,4,4,4)
    for a,b,c,d,e in perm5(ds):
        # convention: repeated q is c,d,e; otherwise use local variables explicitly.
        if i==3 and c==d==e and a<=b<=c and ((c%b==0 and c//b<=a) or (b%2==0 and b//2>=2 and c==3*(b//2)) or a*b%c==0):return True
        if i==4 and c==d==e and b%a==0 and c%a==0:
            for h in divs(math.gcd(b//a,c//a)):
                B=b//(a*h);Q=c//(a*h)
                if a<=B<=Q and B*B+Q*Q-a*B*Q<=math.gcd(B,Q)**2:return True
        if i==5 and a==2 and c==d==e and c>b and (s:=c-b)>=2 and b%s==0 and b//s>=2:return True
        if i==6 and c==d==e:
            for g in divs(math.gcd(b,c)):
                if g<3:continue
                u,v=b//g,c//g
                if v>=2 and 1<=u<=v and (a>=v if v>=3 else a>=4) and a<=K(g):return True
                if u==a and 2<=a<=v:
                    s,r=divmod(v,a)
                    if s+r<=a and (r==0 or a<=g*g and is_pp(v) and v>=3):return True
        if i==7 and c==d==e and a<=b<=c:
            g=math.gcd(b,c);u,v=b//g,c//g
            if v<=2 or (u*u+v*v-a*u*v<=1 and g>=a*a and aux_sufficient(g)):return True
        if i==8:
            for Q in divs(math.gcd(b,c,d,e)):
                if Q<2:continue
                x,y,z=b//Q,c//Q,d//Q
                if 1<=x<=y<=z and e==Q*x*y*z and z*z<=a<=Q*Q and ((Q>=3 and (a<=K(Q) or z==1)) or (Q==2 and a in (2,4))):return True
        if i==9 and c%b==0 and d%c==0:
            g=b;u=c//b;x=d//c
            if e%(u*u*g):continue
            y=e//(u*u*g)
            if u*u*x*y<=a and ((g>=a*a and aux_sufficient(g)) or (y%x==0 and (h:=math.isqrt(y//x))**2==y//x and g%h==0 and (Q:=g//h)>=2 and a<=Q*Q and ((Q>=3 and (a<=K(Q) or u==x==h==1)) or (Q==2 and a in (2,4))))):return True
        if i in (10,12,13,14,15) and b==c and d%b==0 and e%b==0:
            Q=b;s,t=d//Q,e//Q;m=a
            if not 1<=s<=t:continue
            if i==12 and m==Q and s*t<=Q:return True
            if i==10 and s>=2 and s*t<=m and m*t<=s*Q*Q:
                if (Q%2 or Q%4==0) and Q%(s*t)**2==0:return True
                if t%s==0 and (h:=math.isqrt(t//s))**2==t//s and Q%h==0 and Q//h>=3 and m<=K(Q//h):return True
            if i==13 and s>=2 and t>=2:
                if s<=t and Q%t==0 and m*t==s*Q*Q:return True
                for D in divs(Q):
                    if t>D:continue
                    B,L=batch(D,Q//D)
                    if m%(B*D):continue
                    target=m//(B*D)
                    # Solve target=s*h+r*c exactly; bounded by target.
                    for h in range(min(target//s,L,1000)+1):
                        if h and s*s>D*t:continue
                        n=target-s*h
                        if not n:return True
                        for r in range(1,min(s-1,D*t//s,n,100)+1):
                            if n%r==0 and s<=n//r<=L-h:return True
            if i==14 and 2<=s<=t<=Q and Q%t==0:
                B,L=batch(t,Q//t);U=s*Q*Q//t
                if m==U or (L>=(s-1)*(2*s-1) and m%(B*t)==0 and s<=m//(B*t)<=s*L-s) or (s==2 and (Q//t)%4==2 and m%(2*t)==0 and 2*t<=m<=U):return True
            if i==15 and s==2 and t==3 and m in Q15.get(Q,set()):return True
        if i==18 and a%2==0:
            s=a//2
            if s<2:continue
            def valid(m):return (s>=3 and 1<=m<=s*s) or (s==2 and m in (2,4))
            if b%a==0 and (g:=b//a)>=2 and d==e==3*g*s and c%(3*g)==0 and valid(c//(3*g)):return True
            if b==3*s and d==e==4*s and c%4==0 and valid(c//4):return True
        if i==19 and a==2 and b%8==0 and c==9*(b//8) and d==e==12*(b//8):return True
        if i==20 and a==2 and ((b>=2 and b==c==d and e==2*b) or (b%6==0 and (s:=b//6)>=2 and c==b and d==8*s and e==9*s)):return True
        if i==21 and a==2 and c==d==e==b+1 and c>=4:
            if c in (4,27,33) or c%4==0 and c>=12 or c%2 and c>=39 and c!=49 and not is_pp(c) or c%2 and c>=39 and c!=49 and len(factor(c))==1 and next(iter(factor(c).values()))>1:return True
            if any(h%2==0 and c//h>=3 and (c//h)%2 and is_pp(h) and h>=4 for h in divs(c)):return True
    return False

def conditional_parents(i,ds,k):
    """Reverse the transformation, retaining multiplicities and all side conditions."""
    N=len(ds)
    if i==42:
        for q in sorted(set(ds)):
            for r in range(k-1,N-2*k+1):
                if q==2 and r%2:continue
                for _,tail in ((Q,t) for Q,t in equal_tail(ds,r) if Q==q):
                    for aq,bq in set(itertools.permutations(tail,2)):
                        if aq%q or bq%q or aq<2*q or bq<q:continue
                        rem=tail.copy();rem.remove(aq);rem.remove(bq)
                        yield tuple(sorted([aq//q,(bq//q)*q**r]+rem))
    if i==43 and k==2 and N>=6:
        for q,tail in equal_tail(ds,3):
            for aq2 in set(tail):
                if aq2%(q*q) or aq2<2*q*q:continue
                rem=tail.copy();rem.remove(aq2)
                yield tuple(sorted([aq2//(q*q),q]+rem))

def core_aux(ds,k,min_aux=1):
    """Enumerate assignments; repeated or equal roles are not assumed distinct."""
    N=len(ds)
    for q in sorted(set(ds)):
        if not is_pp(q):continue
        for n in range(2*k,min(ds.count(q),N-min_aux-1)+1):
            tail=list(ds)
            for _ in range(n):tail.remove(q)
            for m in sorted(set(tail)):
                aa=tail.copy();aa.remove(m)
                yield q,n,m,aa

def poly046(q,n,m,aa,k):
    p,e=next(iter(factor(q).items()))
    if m>q**(n-2*k+2)*math.prod(aa):return False
    if q==27 and sorted(aa)==[6,9] and 4<=n<=10:return True # explicit source witness
    counts=collections.Counter({e:n})
    for a in aa:
        r=factor(a).get(p,0);c=a//p**r
        if p**r*c*c>q:return False
        s=0
        while p**s<c*c:s+=1
        if r+s>e:return False
        # Each Q is a product of distinct irreducibles of degrees r,s, D of degree r.
        # This is sufficient, not necessary; e.g. repeated factors in one modulus are allowed by the theorem.
        for t in (r,s):
            if t:counts[t]+=1
    return all(v<=irred(p,t) for t,v in counts.items())

def poly046partial(q,n,m,aa,k):
    """Sufficient irreducible-factor witness for the recovered single-auxiliary branch."""
    if len(aa)!=1 or n<2*k or not is_pp(q):return False
    a=aa[0];p,e=next(iter(factor(q).items()))
    r=factor(a).get(p,0);c=a//p**r
    M=p**r*q**(n-2*k+2)
    B=max(1,(m+M-1)//M)
    if B>c or a*B>q:return False
    s=0
    while p**s<c*B:s+=1
    if r+s>e:return False
    counts=collections.Counter({e:n})
    for t in (r,s):
        if t:counts[t]+=1
    return all(v<=irred(p,t) for t,v in counts.items())

def high_strength(i,ds,k):
    N=len(ds)
    if i==44:
        if k!=3:return False
        for q in set(ds):
            if N>=7 and N%2 and ds==tuple(sorted([q]*(N-5)+[q*q]*5)):return True
            if N>=8 and N%2==0 and ds==tuple(sorted([q]*(N-5)+[q*q]*4+[q**3])):return True
        return False
    if i==45:
        r=N-2*k-1
        if k<3 or r<k-1:return False
        for q in set(ds):
            if is_pp(q) and (q>=3 or r%2==0) and q**r>=2*k-1 and ds==tuple(sorted([q*q,q**(r-1)]+[q]*(r+1)+[q**r]*(2*k-2))):return True
        return False
    if i==46:
        return any(poly046(q,n,m,aa,k) or poly046partial(q,n,m,aa,k) for q,n,m,aa in core_aux(ds,k))
    if i==57:
        return k==4 and N==10 and any(q==25 and any(a%5==0 and 2<=a//5<=5 and 2<=m<=3125*(a//5) for a,m in (tuple(tail),tuple(reversed(tail)))) for q,tail in equal_tail(ds,8))
    n=N-2
    if n<2*k:return False
    for q,tail in equal_tail(ds,n):
        if not is_pp(q) or n>q-1:continue
        p,E=next(iter(factor(q).items()));L=n-2*k+2
        for a,m in (tuple(tail),tuple(reversed(tail))):
            if i==47 and p==2 and E>=4 and 10<=a<=q and m<=4*q**L:return True
            if i==48 and p==2 and E>=4 and E%2==0 and 14<=a<=q and any((a-14-8*u)%12==0 for u in range((a-14)//8+1)) and m<=5*q**L:return True
            if i in (47,48):continue
            for r in divs(E):
                if r>=E:continue
                s=p**r;e=E//r
                if a%s or not 2<=a//s<=s:continue
                d=a//s
                if i==49 and m<=2*s*q**L:return True
                if m>a*q**L:continue
                if i==50 and any(r%(2*v)==0 and p**v>=max(3,d) for v in divs(r)):return True
                if i==51 and p==3 and d==3:return True
                if i==52 and d==3 and s>=3 and ((e>=3 and s>=9) or e>=4):return True
                if i==53 and ((s%2==0 and n*s<=2*q) or (s%2 and n<=q//s+1) or (k==2 and n*s<=2*q)):return True
                if i==54 and d==3 and ((p>=5 and r%2 and n*p<=q) or (p==2 and r%4==2 and n*4<=q)):return True
                if i==55 and p==2:
                    b=(d-1).bit_length()
                    # Corollaries 4 and 5 give explicit valid V without field search.
                    if b<=r and n*2**(b*(b-1)//2)<=q:return True
                    if any(u<r and d<=2**(u+1) and n*2**u<=q for u in divs(r)):return True
                if i==56 and p==2 and is_pp(d) and d&(d-1)==0:
                    b=d.bit_length()-1
                    if 2<=b<=r and n*2**(b-2)<=q:return True
    return False

def supported(i,ds,k):
    if k<2:return False
    N=len(ds)
    if i==58:
        if k!=2 or N!=5:return False
        for b,tail in equal_tail(ds,3):
            if 2*b not in tail:continue
            tail=tail.copy();tail.remove(2*b);a=tail[0]
            if ((b==4 or b>=6) and 2<=a<=b*b//2) or (b==3 and a in (2,3)) or (b==5 and (a==2 or 4<=a<=12)):return True
        return False
    if i==59:
        r=2*k-1
        if N!=1+2*r or 2 not in ds:return False
        tail=list(ds);tail.remove(2);d=min(tail)
        return sorted(tail)==[d]*r+[d+1]*r and ((k==2 and d>=3) or all(t>=2*k-1 for t in ppowers(d)+ppowers(d+1)))
    if i==60:
        n=N-2
        if n<2*k:return False
        return any(is_pp(q) and n<=q-1 and any(2<=a<=q and 2<=m<=min(a,q//a)*q**(n-2*k+2) for a,m in (tuple(tail),tuple(reversed(tail)))) for q,tail in equal_tail(ds,n))
    if 44<=i<=57:return high_strength(i,ds,k)
    if i==1:
        return N==4 and len(set(ds))==1 and ds[0]>=3 or N==5 and any((q>=3 and 2<=r[0]<=q*q) or (q==2 and r[0] in (2,4)) for q,r in equal_tail(ds,4))
    if i in range(2,22):return N==5 and five(i,ds)
    if i==22:return N>=6 and any((q>=3 or (N-1)%2==0) and 2<=r[0]<=q**(N-3) for q,r in equal_tail(ds,N-1))
    if i==23:
        n=N-1
        return n>=5 and n%2==1 and any(q==2 and 2<=r[0]<={5:6,7:24,9:100}.get(n,13*2**max(0,n-6)) for q,r in equal_tail(ds,n))
    if i==24:
        if N!=6:return False
        return any((a*b<=q*q or (q>=3 and q%4!=2 and b<=q*q) or (a==2 and q%4!=2 and any(v>=2 for v in factor(q).values()) and b<=2*q*q) or (a==2 and q>=3 and q%2 and 2*b<=3*q*q-q)) for q,(a,b) in equal_tail(ds,4))
    if i==25:
        if N!=7:return False
        return any(q>=3 and q%4!=2 and D<=q and D>=2 and 2<=s[0]<=D*D*q*q for q,r in equal_tail(ds,4) for D,s in equal_tail(r,2))
    if i==26:return N>=2*k+1 and code026(ds,k)
    if i==27:return N==2*k+1 and any(all(x>=2*k-1 or x%2 and k<=x-1 for x in ppowers(q)) and 2<=r[0]<=q*q for q,r in equal_tail(ds,2*k))
    if i==28:return False # witness-dependent Hamming maps and disjoint translates, deliberately human review
    if i==29:
        if N<2*k+2:return False
        n=N-1
        for m in set(ds):
            tail=list(ds);tail.remove(m)
            for q in set().union(*(factor(d) for d in tail)):
                active=[d for d in tail if d%q==0];nu=len(active)-2*k
                if nu<1:continue
                lower=max(n,max(d//q if d%q==0 else d for d in tail))
                r=lower
                while r**k+r**(k-1)<=q:
                    if is_pp(r):
                        if m<=q**(nu+1)*(q//r**(k-1)):return True
                        break
                    r+=1
        return False
    if i==30:
        if N<5:return False
        for q,tail in equal_tail(ds,3):
            for big in set(tail):
                aa=tail.copy();aa.remove(big)
                if aa and big==q*math.prod(aa) and q>=max(x*x for x in aa):return True
        return False
    if i in (31,32):return False # C(k,M) and size/divisibility prerequisites not automatically certified
    if i==33:return N==2*k+1 and any(condition033(m,Q,s,k) for m,Q,s in shapes(ds,k))
    if i in (34,40,41):
        if N!=7:return False
        for q4,t in equal_tail(ds,3):
            if q4%4:continue
            q=q4//4
            for q8,r in equal_tail(t,3):
                if q8!=8*q:continue
                m=r[0]
                if i==34 and q>=4 and factor(q).get(3,0)!=1 and 8<=m<=8*q*q:return True
                if i==41 and q==6 and m in Q6:return True
                if i==40 and q%3==0 and q//3>=4 and (q//3)%3 and 8<=m<=8*q*q and 8*q*q-m not in TERNARY_DEFICITS:return True
        return False
    if i==35:
        if N!=5:return False
        # m,aQt,Qs,Qu,QS. Enumerate common Q and square divisors a² of s.
        for m,b,c,d,e in perm5(ds):
            for Q in divs(math.gcd(b,c,d,e)):
                if Q<3:continue
                S0=c//Q;u=d//Q;S=e//Q
                for a in divs(b//Q):
                    if a<2 or S0%(a*a):continue
                    h=S0//(a*a);t=b//(a*Q)
                    if not (2<=t<=a*h and 2<=u<=a*h and S==t*S0*u and a**3*h*h<=m):continue
                    if a<=m and m%a==0 and m<=a*K(Q):return True
                    root=math.isqrt(a)
                    if root>=2 and root*root==a and u%root==0 and m<=K(root*Q):return True
        return False
    if i==36:return N==7 and any(q==4 and 2<=r[0]<=16 for q,r in equal_tail(ds,6))
    if i==37:return N==7 and any((q==6 and (2<=r[0]<=24 or r[0]==27)) or (q==10 and 2<=r[0]<=65) for q,r in equal_tail(ds,6))
    if i==38:return False # requires separately witnessed six-party cross-trace family
    if i==39:return N==7 and any(q%4==0 and q//4>1 and (q//4)%2 and all(x>=5 for x in ppowers(q//4)) and 2<=r[0]<=q*q for q,r in equal_tail(ds,6))
    return False

def signature(row):
    return hashlib.sha256(json.dumps([row.get(k) for k in ('id','formula','strength','parties','summary','proof')],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()

# Explicitly reviewed source-register fingerprints prevent silently applying old
# predicates to changed statements. Update after checking the changed proof.
FINGERPRINTS={'QMOA-001': '2b5b0c652ceb6c880a89217d9374daedaf2d49d2b5eb089c7505dc84cc20a5d7', 'QMOA-002': 'e40bee7020c49953c90d9460d5593ec6981e9b01f4d8ea8d12a612213953fd7b', 'QMOA-003': 'caae32d6233a2c72718b92e6279c6c47b5e630bb506fcd4e8716d780e948d215', 'QMOA-004': 'a1a967a99ce01723e882b8a764a64d124ebccef7fc7a0bdc10653720bcdfc3b6', 'QMOA-005': 'a23c4b4f8b8986d95f0b09bca1d4c95fd6535e9c12bb3630a51d616725316dae', 'QMOA-006': 'a0d79be45247b228a46d815d6a4538fbca892948fa67c106c9ea3cd2f997e5c3', 'QMOA-007': '2f0684111cb13981395eaa1d543aa58d37d4ba702b105c144e66f3504bb68f85', 'QMOA-008': '6682ecc3a01a37cbbfdb28f33efbfba13e42b85f54e160ed74da8da773201dcb', 'QMOA-009': '65e77c7469d4c1e02cd2a5585280bcc80005eb0ca9563c42ec93314e3d21edbf', 'QMOA-010': '2b70fd86fbcff724d85c05aa0edddfe2180bf829161a47222717c7fb5480f875', 'QMOA-011': '8d7cb7841e6adcb3902ca8e1f0f3c15ebabbceb465dc888ecb12be37b6111441', 'QMOA-012': 'd2bf7aed7962432e471110117a680374a0f8faadf57dcbf4dc440e9c11a86f48', 'QMOA-013': '974df5698042eb81b9125f17146bc76fdad42fcfec7e733c819ba375e91441dc', 'QMOA-014': 'fa7a74aee3839542682adaa6553265ce83920e4760d3ac08c7abb9f42fa044b9', 'QMOA-015': '7d3aa9b0111a543220d1d4cdb8890acd8c7cf49fd0a05ef9f388dda4160a8e75', 'QMOA-016': '3e88619578be2f1f7f01466772b3288a57b3718ff2d8317f07c7727b0d9cc97e', 'QMOA-017': '9d67c4bb95e52428e8e6e6620d6faef0244e51918481c63e3a1bd088e76a060d', 'QMOA-018': 'e1eb73aef0eccc14756ecd5197adc0e33525661adf80fe1053849415ce636c73', 'QMOA-019': 'b4f824a118e73b91bd6560107763de78c8ee3a062b295bcbb66fd619f45851a9', 'QMOA-020': 'c83ea0dad8689e980e3ab8d6dafc5434c81cfc0fc5aa855064032b3e012f306c', 'QMOA-021': '4d269e72610c8e1997d355795501423df5dbc31525263de2a548bb95bf9b8226', 'QMOA-022': 'fae8f3f623c2a25be4e1e44739e917675176349f96781b6daebdb844285bad7b', 'QMOA-023': 'fb682d0d0bad5aed9eacd101f5f1e50238f8e213a95aec9cc6bc6379468828a6', 'QMOA-024': '6383fc5b29350d9dc601953b4d78c75196d1a901095707bd12216e4888500ad3', 'QMOA-025': 'c1957e58ac2222b2e7c7103f65711e176ab158b9e3f8d66b2dd9cf5da769d6dc', 'QMOA-026': '9e3b60ba1362ffb674f1973758dad83f1e89ff8d8cdbe5d60174239784cf38e0', 'QMOA-027': '9683d848510e84398bf83a2fdbff12a3fdf41033abe65e0b649260bf5f22181d', 'QMOA-028': '15d102bb425a101e5c57be992670423f1aa1d14b74bf91772c49ea0519d1ab5c', 'QMOA-029': '5e0eca46e1234781b021807f98dcdb58bfdba6ee23989779121052358745b61c', 'QMOA-030': 'bd9107670e5e7af7c42f93c481bb8d0e914b1de245c5af40ddd522397298888a', 'QMOA-031': 'ef0c7ae600af1c2332d91083012c6783bf088a78098fa29da6a3fecf75200029', 'QMOA-032': 'a744ed1e77ba2488998b66537ef0d3b96629b7c7e1fcc7d8d00a6938f469bcbd', 'QMOA-033': '197ed41a83eccd4c70a3f9efa2262caeb7d4561bdf3fcdb1ce1e21f6e82b95dd', 'QMOA-034': '0116be5c361afce571968c9df4936bdd2490c1f6d66c0b0325ca8b6b735f4ae4', 'QMOA-035': 'dcd3e31edb817027d5be8b063504deec262ad2d9e84ef84165739ae75c64824b', 'QMOA-036': '9fec4023c46c435035e3863f714cfc58b4d34fc8b54e8b9567705d433a32ebf3', 'QMOA-037': '8e843c4f6dbc17a4109196432537121220753086088cfebfca6c0d1b15da0505', 'QMOA-038': 'b8f49dc49b31a669912fa43c5112fb37c3accaa32e31e9c995d861a19cbcda8c', 'QMOA-039': 'd22a68c0beb8e513f57d608668bd0ad0d07c5e0582649442e9cbf460401641c9', 'QMOA-040': '4a5eab19322fe63d68965845d843578515910988ce9ac7c1cab0109e64a9f5f7', 'QMOA-041': 'f01088928847d8c31983d1c6d769b47be7952590c6d957fcb80960517cf3af75'}
FINGERPRINTS.update({'QMOA-042': '498faacf0d1d001403e8441ac0de08d5a1710499be7ab3d56e25f6a37bfad75e', 'QMOA-043': '8e0a1e68db801e21178868656336749c95e915445f857be6afc2465be574a9c0', 'QMOA-044': '61d71d0f3fd27a4fd5cd4704959ee959412ecd412df8aba1dcbe41ae9c1b8445', 'QMOA-045': '99f21a2b143b604b1ea061dcfe7fde81e48eaac78bf227c35fdda70213187410', 'QMOA-046': '7ed6fadd519de46d00cdb66eb129a64f26ee96c9e856e25279c7df8672ea12cf', 'QMOA-047': '9c1c85e490ccda1eaf97d60ec29acb8d75468de512ba9ecad989e31d2ce447d9', 'QMOA-048': '0466eae17313d2cda56a12a919d316a747815af0303284b868e2c0fd4d927ce3', 'QMOA-049': '8d57eef535ebe593d3d4093b972ff78f0a279e180a390a4165af0c36db2b35e1', 'QMOA-050': '1d1d7a23aa03b2380c8f866f50dbe87ec56b73e9b67fd585cecaf00a2109c250', 'QMOA-051': 'eeda32de6804867b418c7d953ba9a397fbab507e2f7bcdd6e515e0df4b68aee5', 'QMOA-052': 'ccd1833f1a92ea374bc515b3e7e58f30835f82a954e2f0c0964fadc6caeac74e', 'QMOA-053': 'a6c7ecc4648b27cdc98339a9c881d486e8d8917d6bcd4a4cad7037f6e509f979', 'QMOA-054': 'ad728ef3a4fdfe490bb4b0a2cc195ac0c3cbf97248a316e89f4407ed31a64298', 'QMOA-055': '247edffe710f9aa36de38f5360def43abd767f92ca0b2a256cfcc72a9250337e', 'QMOA-056': 'c75811befb0c82c6246696fd47678f19104f6bbcb70c7d5c7d99724da06aa4e1', 'QMOA-057': 'c16f23e73f70afea534233ccfd96bed6c8aea2d52d6f53d9da52c432b821a3cb'})
PARTIAL={6:'only the K(g) and known prime-power Latin-square branches',7:'OA field-construction branch only',9:'known OA and square-factor branch only',11:'direct gcd inequality only; iterative extraction not evaluated',13:'exact endpoint; bounded batch search h≤1000 and r≤100 (larger witnesses remain untested)',21:'explicit branches and prime-power Latin-square branch only',26:'one layer per prime; distinct irreducible witness counts only',29:'all q-divisible parties active and minimal feasible prime-power r',40:'sufficient range except ten deficits; outside not classified'}
PARTIAL.update({
42:'reverse recursion; confirms only if an input parent is indexed at sufficient strength; unwitnessed output shapes at source strength are flagged for review',
43:'reverse recursion; confirms only if an input parent is indexed at sufficient strength; unwitnessed output shapes at source strength are flagged for review',
46:'Both CRT branches via distinct irreducible-factor witness counts and the explicit q=27 specialization; other polynomial witnesses not searched',
55:'proved Corollaries 4 and 5 only; other binary subspaces not exhaustively searched',
})
FINGERPRINTS.update({'QMOA-046': '929650fe7912ec728539f07dcf94d895f135761bf978f8ac84aa6bc6e5fb2366'})
UNIMPLEMENTED={28:'Hamming-map and disjoint-translate witnesses',31:'full C(k,M) size hypotheses',32:'full C(k,M) size hypotheses',38:'six-party cross-trace family witness'}

FINGERPRINTS.update({'QMOA-058': '53425532f01125b1ab260f0e134be01f54caae05f52bc5e6ba9cd55572a25204', 'QMOA-059': '93bb960d86559b38ec13d19b936098d5aade106edb8d0e42d16c635b56bde737', 'QMOA-060': '8eef35b3d77283a6832df1128bcfa22f95a325bc1a030fe4b49f9f6255c92b3c'})
PARTIAL[59]="Only the adjacent-dimension corollary with known parent existence; other conditional witnesses require manual review."

def read_json(path,url):
    if path: raw=Path(path).read_bytes()
    elif url in (RESEARCH_URL,POINTS_URL):
        req=urllib.request.Request(url,headers={'User-Agent':'GeXi-hub-QMOA-overlap-screen'})
        with urllib.request.urlopen(req,timeout=30) as f:raw=f.read(16_000_001)
    else:raise ValueError('Unsupported URL')
    if len(raw)>16_000_000:raise ValueError('Input too large')
    return json.loads(raw),hashlib.sha256(raw).hexdigest()

def validate(points,research):
    if not isinstance(points,list) or not points:raise ValueError('No literature points')
    if not isinstance(research,list) or not research:raise ValueError('No research rows')
    ids=set()
    for p in points:
        if p['id'] in ids:raise ValueError('Duplicate literature ID')
        ids.add(p['id'])
        if not isinstance(p['dimensions'],list) or len(p['dimensions'])<2 or any(type(x)!=int or x<2 for x in p['dimensions']):raise ValueError('Invalid point dimensions')
        if type(p['strength'])!=int or not 1<=p['strength']<=len(p['dimensions'])//2:raise ValueError('Invalid strength')
        if p['status'] not in ('existence','nonexistence') or not isinstance(p['evidence'],str) or not p['evidence'].strip():raise ValueError('Invalid evidence/status')
    ids=set()
    for r in research:
        if r['id'] in ids:raise ValueError('Duplicate research ID')
        ids.add(r['id'])

def scan(points,research):
    validate(points,research)
    # Index source-backed existence of a parent at equal or higher strength.
    parent_witness={}
    for p in points:
        if p['status']=='existence':
            key=tuple(sorted(p['dimensions']))
            if key not in parent_witness or parent_witness[key]['strength']<p['strength']:parent_witness[key]=p
    results={}
    for r in sorted(research,key=lambda r:r['id']):
        rid=r['id'];i=int(rid.split('-')[-1]) if re.fullmatch(r'QMOA-\d+',rid) else -1
        out={'confirmed_matches':[],'potential_conflicts':[],'candidate_needing_review':[]}
        results[rid]=out
        if FINGERPRINTS.get(rid)!=signature(r):
            out.update(status='review_required',reason='Unrecognized or changed register statement; predicate not applied.');continue
        if i in UNIMPLEMENTED:
            out.update(status='review_required',reason='Predicate not automated: '+UNIMPLEMENTED[i])
            # Narrow tuple-shape candidates, not certified family membership.
            for p in points:
                if p['status']!='existence':continue
                ds=tuple(sorted(p['dimensions']));ell=p['strength'];N=len(ds)
                if i in (31,32) and N%2 and N>=5:
                    k=(N-1)//2
                    ok=ell>=k and any(math.prod(sf)<=m and m*math.prod(sf)<=Q*Q*min(sf)**2 for m,Q,sf in shapes(ds,k))
                elif i==38 and N==7:
                    k=3;ok=ell>=k and any(q%6==0 and (2<=tail[0]<=23*(q//6)**2 or tail[0]%3==0 and 3<=tail[0]<=27*(q//6)**2) for q,tail in equal_tail(ds,6))
                else:continue
                if ok:
                    out['candidate_needing_review'].append(dict(literature_id=p['id'],dimensions=list(ds),source_strength=ell,research_strength=k,evidence=p['evidence'],source_status=p['status'],label='tuple_shape_only_additional_hypotheses_not_checked'))
            out['candidate_needing_review'].sort(key=lambda x:(x['dimensions'],x['source_strength'],x['literature_id']))
            continue
        if i in PARTIAL:out['partial_predicate_scope']=PARTIAL[i]
        for p in points:
            ds=tuple(sorted(p['dimensions']));ell=p['strength'];N=len(ds)
            kk=range(2,N//2+1) if r['strength']=='k' else [int(r['strength'])]
            for k in kk:
                if i in (26,29) and k>ell and p['status']=='existence':continue
                if i in (42,43):
                    parents=tuple(sorted(set(conditional_parents(i,ds,k))))
                    if not parents:continue
                    witnesses=[parent_witness[parent] for parent in parents if parent in parent_witness and parent_witness[parent]['strength']>=k]
                    if not witnesses:
                        if ell==k:
                            out['candidate_needing_review'].append(dict(literature_id=p['id'],dimensions=list(ds),source_strength=ell,research_strength=k,evidence=p['evidence'],source_status=p['status'],label='conditional_output_shape_parent_not_indexed'))
                        continue
                elif not supported(i,ds,k):continue
                match=dict(literature_id=p['id'],dimensions=list(ds),source_strength=ell,research_strength=k,evidence=p['evidence'],source_status=p['status'])
                if i in (42,43):
                    witness=sorted(witnesses,key=lambda p:(-p['strength'],p['id']))[0]
                    match['parent_witness']={field:witness[field] for field in ('id','dimensions','strength','evidence')}
                if p['status']=='existence' and ell>=k:
                    match['label']='confirmed_point_overlap_stronger_strength' if ell>k else 'confirmed_point_overlap_same_strength'
                    match['evidence_category']='source_reported' if p['evidence'].startswith('source-reported') else 'derived_or_replayed'
                    out['confirmed_matches'].append(match)
                elif p['status']=='nonexistence' and ell<=k:
                    match['label']='potential_existence_nonexistence_conflict_review_required';out['potential_conflicts'].append(match)
                else:
                    match['label']='same_tuple_different_strength_not_overlap';out['candidate_needing_review'].append(match)
        for name in ('confirmed_matches','potential_conflicts','candidate_needing_review'):
            out[name].sort(key=lambda x:(x['dimensions'],x['source_strength'],x['research_strength'],x['literature_id']))
        out['status']='point_matches_found' if out['confirmed_matches'] else 'no_match_in_screened_points'
        out['reason']='Point membership only; unmatched parameters, unscreened literature and omitted predicates remain unresolved. No novelty or priority inference.'
    return results

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--points');ap.add_argument('--research');ap.add_argument('--json-report',help='Write deterministic machine-readable report')
    ap.add_argument('--job-summary',help='Write Markdown summary to this local path')
    args=ap.parse_args()
    points,ph=read_json(args.points,POINTS_URL)
    research,rh=read_json(args.research,RESEARCH_URL)
    results=scan(points,research)
    report=dict(schema_version=1,points_sha256=ph,research_sha256=rh,point_records=len(points),research_records=len(research),scope='Finite literature index versus explicitly implemented statement predicates; no proof, full literature or priority audit.',results=results)
    if args.json_report:Path(args.json_report).write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    lines=['# QMOA overlap screening','',report['scope'],'',f'Literature points: {len(points)} · Research records: {len(research)}', '', f'Literature input SHA-256: `{ph}`', f'Research input SHA-256: `{rh}`', '', '| Research ID | Matching points/strengths | Potential conflicts | Review candidates | Status |','|---|---:|---:|---:|---|']
    for rid,out in results.items():
        lines.append(f"| {rid} | {len(out['confirmed_matches'])} | {len(out['potential_conflicts'])} | {len(out['candidate_needing_review'])} | {out['status']} |")
    lines+=['','A confirmed match means exact dimension-multiset membership under the coded sufficient hypotheses and matching or higher literature strength. Source-reported evidence and derived/replayed evidence are retained separately. An unmatched row does not establish novelty, nonexistence or completeness.']
    lines+=['','## Exact point memberships (source evidence retained)','']
    for rid,out in results.items():
        selected=out['confirmed_matches']+out['potential_conflicts']
        if not selected:continue
        lines+=['<details>','<summary>'+rid+' ('+str(len(selected))+')</summary>','','| Literature ID | Dimensions | Strength (source → research) | Evidence | Label |','|---|---|---|---|---|']
        for m in selected:
            safe=lambda x:str(x).replace('|','\\|').replace('\n',' ').replace('<','&lt;')
            lines.append(f"| {safe(m['literature_id'])} | {safe(','.join(map(str,m['dimensions'])))} | {m['source_strength']} → {m['research_strength']} | {safe(m['evidence'])} | {safe(m['label'])} |")
        lines+=['','</details>','']
    lines+=['','## Predicates requiring human review','']
    for rid,out in results.items():
        if out['status']=='review_required':lines.append(f"- {rid}: {out['reason']} ({len(out['candidate_needing_review'])} tuple-shape candidates).")
        elif out.get('partial_predicate_scope'):lines.append(f"- {rid}: {out['partial_predicate_scope']}.")
    summary='\n'.join(lines)+'\n'
    print(summary,end='')
    if args.job_summary:Path(args.job_summary).write_text(summary,encoding='utf-8')
if __name__=='__main__':main()
