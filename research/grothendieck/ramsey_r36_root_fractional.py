"""18-site miss-budget test. Exhaust 12/13-site cores by rooting legal (3,5)
graphs in turn: B' is a (3,4) core with <=8 sites, and A' has <=4 sites.
Deduplicate without assuming extension to a maximal graph. Dual feasibility
and the strict bound are checked with integers, even for numerical pivots."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from ramsey_typed_overlap_growth import extensions,key

def canonical(g):
 n=len(g);V=tuple(range(n))
 def rec(cells):
    while True:
        masks=[sum(1<<x for x in c) for c in cells];new=[]
        for c in cells:
            group={}
            for v in c:group.setdefault(tuple((g[v]&s).bit_count() for s in masks),[]).append(v)
            new.extend(tuple(group[t]) for t in sorted(group))
        if len(new)==len(cells):break
        cells=new
    for j,c in enumerate(cells):
        if len(c)>1:return min(rec(cells[:j]+[(v,),tuple(x for x in c if x!=v)]+cells[j+1:]) for v in c)
    p=[s[0] for s in cells];return tuple(sum(((g[v]>>w)&1)<<i for i,w in enumerate(p)) for v in p)
 return rec([V])

def parents(n,levels):
 out=set()
 for a in range(5):
    b=n-1-a
    if not 0<=b<len(levels):continue
    for g in levels[b].values():
        I=[s for s in range(1<<b) if all(not(s&g[i]) for i in range(b) if s>>i&1)];test=[{u for u in range(1<<b) if all(u&s for s in I if s.bit_count()==5-l)} for l in range(2,a+1)]
        def visit(rows,start):
            if len(rows)==a:
                G=tuple(g[i]|sum(1<<(b+j) for j,s in enumerate(rows) if s>>i&1) for i in range(b))+tuple(s|(1<<(n-1)) for s in rows)+(((1<<a)-1)<<b,);out.add(canonical(G));return
            for j in range(start,len(I)):
                r=I[j]
                if all(__import__('functools').reduce(int.__or__,t,r) in ok for l,ok in enumerate(test,2) for t in combinations(rows,l-1)):visit(rows+[r],j)
        visit([],0)
 return sorted(out)

def simplex(A,b):
 m=len(A);n=len(A[0]);T=[list(map(float,row))+[float(i==j) for j in range(m)]+[float(b[i])] for i,row in enumerate(A)]+[[-1.]*n+[0.]*(m+1)];basis=list(range(n,n+m));eps=1e-8
 for _ in range(1500):
    e=next((j for j,v in enumerate(T[-1][:-1]) if v< -eps),None)
    if e is None:break
    _,_,l=min((round(row[-1]/row[e],8),basis[i],i) for i,row in enumerate(T[:-1]) if row[e]>eps);basis[l]=e
    T[l]=[v/T[l][e] for v in T[l]];pivot=T[l]
    for i,row in enumerate(T):
        f=row[e]
        if i!=l and abs(f)>eps:T[i]=[v-f*p for v,p in zip(row,pivot)]
 else:raise RuntimeError('pivot limit')
 x=[0.]*n
 for j,row in zip(basis,T):
    if j<n:x[j]=row[-1]
 return x,T[-1][n:n+m]

def verify(g,goal):
 n=len(g);I=[s for s in range(1<<n) if all(not(g[i]&s) for i in range(n) if s>>i&1)];M=[s for s in I if not any(s!=t and s&t==s for t in I)];b=[5-s.bit_count() for s in I];A=[[int(not s&t) for t in M] for s in I]
 y=[int(s.bit_count()==4) for s in I]
 def bound(y):return sum(i*j for i,j in zip(y,b)),min(sum(v*w for v,w in zip(col,y)) for col in zip(*A))
 top,bot=bound(y)
 if top<goal*bot:return 'uniform',top,bot
 from fractions import Fraction as F
 x,y=simplex(A,b);y=[max(0,round(v*1000000)) for v in y];top,bot=bound(y)
 if top<goal*bot:return 'weighted',top,bot
 x=[F(v).limit_denominator(10000) for v in x];assert min(x)>=0 and sum(x)>=goal and all(sum(u*v for u,v in zip(row,x))<=cap for row,cap in zip(A,b));return 'fraction fits',sum(x),[(m,str(v)) for m,v in zip(M,x) if v]
if __name__=='__main__':
 levels=[{0:()}]
 for _ in range(8):
    d={}
    for g in levels[-1].values():
        for t in extensions(g):d.setdefault(key(t),t)
    levels.append(d)
 for n in [13,12]:
    gs=parents(n,levels);C=Counter();first=True
    for g in gs:
        kind,a,b=verify(g,17-n);C[kind]+=1
        if kind=='fraction fits' and first:print('witness',g,a,b,flush=True);first=False
    print(n,len(gs),C,flush=True)
    if n==12:
        for g in gs:
            I=[s for s in range(1<<n) if all(not(g[i]&s) for i in range(n) if s>>i&1)];M=[s for s in I if not any(s!=t and s&t==s for t in I)]
            rows=next((r for r in combinations_with_replacement(M,4) if all(sum(not (s&t) for t in r)<=5-s.bit_count() for s in I)),None)
            if rows:
                G=tuple(g[i]|sum(1<<(12+j) for j,s in enumerate(rows) if s>>i&1) for i in range(12))+tuple(s|(1<<16) for s in rows)+(15<<12,)
                for r,c in [(3,1),(6,0)]:assert not any(all((G[x]>>y)&1==c for x,y in combinations(t,2)) for t in combinations(range(17),r))
                print('17-site witness: core',g,'rows',rows);break
        else:raise AssertionError('no 17-site witness')
