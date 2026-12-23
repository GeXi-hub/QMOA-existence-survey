#!/usr/bin/env python3
"""Source-family tuple, provenance, and finite evaluation-matrix checks.
Does not reprove the full twelve-level OA parent or assess worldwide priority.
"""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from math import prod
import json
root=Path(__file__).resolve().parent
audit=json.loads((root/'pang-high-strength-audit.json').read_text())
p=json.loads((root/'literature-points.json').read_text())
by={(r['strength'],tuple(r['dimensions'])):r for r in p}
assert len(by)==len(p)
# A product-basis split cannot decrease the number of differing coordinates.
# A strength-k selection of split parties depends on at most k original coordinates.
def ex5(a,b,c):return tuple(sorted([12]*(8-a-b-c)+[6]*a+[4]*b+[3]*(b+c)+[2]*(a+2*c)))
S={ex5(a,b,c):(a,b,c) for a,b,c in product(range(9),repeat=3) if 1<=a+b+c<=8}
assert len(S)==164 and len(audit['example5']['printed_examples'])==34
for r in audit['example5']['printed_examples']:
 a,b,c=r['split_counts'];assert tuple(r['printed_dimensions'])==ex5(a,b,c)==tuple(r['family_dimensions'])
 assert len(r['printed_dimensions'])==r['printed_n'] and 24<=r['page']<=25
assert all((3,d) in by and by[3,d]['status']=='existence' for d in S)
new3=[r for r in p if r.get('family_id')=='L-756'];assert len(new3)==145
for r in new3:
 a,b,c=r['split_counts'];assert tuple(r['dimensions'])==ex5(a,b,c)
 assert (r['evidence'].startswith('source-reported'))==(a+b+c<=4)
M=Counter()
for a,b,c,d,e,f in product(range(9),repeat=6):
 t=a+b+c+d+e+f
 if 1<=t<=8:M[tuple([2]*(b+3*c+2*e+f)+[4]*(b+d)+[7]*(a+b+c)+[8]*a+[14]*(d+e)+[28]*f+[56]*(8-t))]+=1
assert sum(M.values())==3002 and len(M)==2078
actual={tuple(r['dimensions']):len(r['pages']) for r in audit['supplement_rows']}
assert dict(M)==actual and all(36<=page<=59 for r in audit['supplement_rows'] for page in r['pages'])
assert all((4,d) in by for d in M)
new4=sorted((r for r in p if r.get('family_id')=='L-757'),key=lambda r:r['id'])
assert len(new4)==2078
for j,r in enumerate(new4,1):
 ds=tuple(r['dimensions']);assert ds==sorted(M)[j-1] and r['id']==f'P-EX6-{j:04d}'
 assert r['source_occurrences']==M[ds] and r['evidence']=='source-reported supplement tuple'
 assert r['source_pages']==sorted(set(audit['supplement_rows'][j-1]['pages']))
# Independent finite-field Vandermonde rank checks. Polynomial digits in GF(p).
class Field:
 def __init__(self,p,m=1,mod=None):self.p=p;self.m=m;self.q=p**m;self.mod=mod
 def digits(self,a):return [(a//self.p**i)%self.p for i in range(self.m)]
 def val(self,a):return sum(v*self.p**i for i,v in enumerate(a[:self.m]))
 def add(self,a,b):return self.val([(x+y)%self.p for x,y in zip(self.digits(a),self.digits(b))])
 def neg(self,a):return self.val([(-x)%self.p for x in self.digits(a)])
 def mul(self,a,b):
  if self.m==1:return a*b%self.p
  s=[0]*(2*self.m-1)
  for i,x in enumerate(self.digits(a)):
   for j,y in enumerate(self.digits(b)):s[i+j]=(s[i+j]+x*y)%self.p
  for k in range(len(s)-1,self.m-1,-1):
   c=s[k]
   for j,v in enumerate(self.mod):s[k-self.m+j]=(s[k-self.m+j]-c*v)%self.p
  return self.val(s)
 def inv(self,a):return next(b for b in range(1,self.q) if self.mul(a,b)==1)
 def power(self,a,n):
  x=1
  for _ in range(n):x=self.mul(x,a)
  return x
 def rank(self,A):
  A=[list(r) for r in A];r=0
  for j in range(len(A[0])):
   a=next((i for i in range(r,len(A)) if A[i][j]),None)
   if a is None:continue
   A[r],A[a]=A[a],A[r]
   inv=self.inv(A[r][j]);A[r]=[self.mul(x,inv) for x in A[r]]
   for i in range(r+1,len(A)):
    f=A[i][j];A[i]=[self.add(x,self.neg(self.mul(f,y))) for x,y in zip(A[i],A[r])]
   r+=1
  return r
def check(F,k):
 # Evaluate degree < k polynomials at 2k points, using infinity if needed.
 cs=[[F.power(a,i) for i in range(k)] for a in range(min(F.q,2*k))]
 if len(cs)<2*k:cs.append([0]*(k-1)+[1])
 assert len(cs)==2*k
 n=0
 for ix in combinations(range(2*k),k):
  assert F.rank([cs[i] for i in ix])==k;n+=1
 return n
checks=0
for F,k in [(Field(7),4),(Field(2,3,[1,1,0]),4),(Field(3,2,[1,0]),5),(Field(11),5),(Field(11),6),(Field(13),6)]:
 checks+=check(F,k)
assert checks==2492
for k,a,b in [(5,9,11),(6,11,13)]:
 for t in range(1,2*k+1):
  ds=tuple(sorted([a*b]*(2*k-t)+[a]*t+[b]*t))
  r=by[k,ds];assert r['family_id']=='L-755' and r['split_count']==t
  assert r['evidence'].startswith('source-method')
for r in p:
 if 'family_id' not in r:continue
 ds=r['dimensions'];k=r['strength'];run=r['source_run']
 # k-party product divides run under the source parent; complement has enough distinct basis labels.
 # Multiple dimensions may repeat: use counts to avoid enumerate all physical subsets.
 assert prod(ds[:-k])>=run and prod(ds[-k:])<=prod(ds[:-k])
 for div in set(prod(x) for x in combinations(ds,k)):assert run%div==0
print(f'PASS: 164 Ex.5 tuples (145 incremental); 3002 supplement rows collapse to 2078 exact strength-four tuples; 22 source-method strength-five/six illustrations; {checks} full-rank finite-field cut checks.')
