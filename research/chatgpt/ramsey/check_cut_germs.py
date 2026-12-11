"""Exact cut at t=(1+e)/2; compare e=0 and both one-sided germs.
Coordinates use marked length 2. Affine polynomials are (constant, slope).
No numerical epsilon, model search, or input peak table.
"""
from itertools import combinations, product

# A one-sided germ uses e = side * h, with h positive and infinitesimal.
# Equality compares all coefficients. The first nonzero coefficient gives
# the sign for all sufficiently small h>0. Only finitely many tests occur.
from collections import Counter
from functools import lru_cache


def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def mul(a,b): return a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[1]*b[1]
def dot(x,y): return add(mul(x[0],y[0]),mul(x[1],y[1]))
def diff(x,y): return sub(x[0],y[0]),sub(x[1],y[1])

def frame(arm):
    z=(0,0); two=(2,0); cut=add(two,arm)
    p=(z,z); q=(two,z); poly=(p,q,(two,arm),(arm,two),(z,two))
    def flip(k,x):
        a,b=x
        return ((sub((4,0),a),b),(sub(cut,b),sub(cut,a)),(a,sub((4,0),b)),(neg(a),b))[k]
    return poly,flip

def read(side, *, arm=None, unit=None, positive=None, geometry=frame, hinges=(0,1,2,3)):
    poly,flip=geometry((1,-side) if arm is None else arm); p,q=poly[:2]
    if unit is None:unit=lambda d:d==(4,0,0)
    if positive is None:positive=lambda a:next((u for u in a if u),0)>0
    copies=[poly]+[tuple(flip(k,x) for x in poly) for k in hinges]
    live=list(dict.fromkeys(x for c in copies for x in c)); n=len(live)
    def src(x,y):
        if x==y or x not in poly or y not in poly:return 0
        return 1 if (poly.index(x)-poly.index(y))%5 in (1,4) else 2
    words=[]
    for i in range(len(hinges)):
        a,b=p,q
        for j in range(i,len(hinges)):
            a,b=flip(hinges[j],a),flip(hinges[j],b)
            if not(a in live and b in live):break
            words.append(hinges[i:j+1])
    def undo(w,x):
        for k in reversed(w):x=flip(k,x)
        return x
    @lru_cache(None)
    def base(x,y):
        if x==y:return 0
        d=diff(x,y); v=src(x,y) | int(unit(dot(d,d)))
        for w in words:v |= src(undo(w,x),undo(w,y))
        return v
    def root(x):
        v=0
        if x in poly:return v
        for k in hinges:
            y=flip(k,x); b=flip(k,p)
            if y not in poly:continue
            if b==p:v |= src(p,y)
            elif b[1]==p[1]:
                inside=positive(dot(diff(b,p),diff(x,p))) and positive(dot(diff(p,b),diff(x,b)))
                v |= 1 if inside else 2
            else:v |= 1 if b[1]==x[1] else 2
        return v
    def obs(x,y):
        v=base(x,y)
        if x==p:v |= root(y)
        if y==p:v |= root(x)
        if x not in poly and y not in poly:
            for i,j in product(hinges,repeat=2):
                a,b=flip(i,x),flip(j,y)
                if a==b or a not in poly or b not in poly:continue
                signs={src(a,b),base(a,x),base(a,y),base(b,x),base(b,y)}
                if signs=={1}:v |= 2
                if signs=={2}:v |= 1
        return v
    return live,{(i,j):obs(live[i],live[j]) for i,j in combinations(range(n),2)}


def complete(t,n):
    # Order-four instance of PGALocalOrderLaw.Pass, with one root partner pass.
    assert 5<=n<=17
    V=set(range(n))
    def at(x,y):return t.get(tuple(sorted((x,y))),0)
    def may(c,x,y):return x!=y and at(x,y)!=3-c
    def excluded(c,x,y):
        if at(0,x)!=c or at(0,y)!=c:return False
        pool={z for z in V-{y} if may(c,0,z) and may(c,x,z)}
        viable={z for z in pool if at(y,z)!=c and any(at(y,w)!=c and at(z,w)!=c for w in pool-{z})}
        return len(viable)<2
    def seed(x,y):return sum(3-c for c in (1,2) if excluded(c,x,y) or excluded(c,y,x))
    if n==17:t={e:v or seed(*e) for e,v in t.items()}
    while True:
        flags={}
        for a,x in (product(V,repeat=2) if n==17 else ()):
            v=at(a,x)
            if v not in (1,2):continue
            for i,j in product((1,2),repeat=2):
                quota=(3 if i==v else 4) if i==j else 4
                maybe=sum(may(i,a,z) and may(j,x,z) for z in V)
                sure=sum(at(a,z)==i and at(x,z)==j for z in V)
                flags[a,x,i,j]=(maybe==quota,sure==quota)
        def force(x,y):
            out=0
            for c in (1,2):
                common={z for z in V if at(x,z)==at(y,z)==3-c}
                if any(at(a,b)==3-c for a,b in combinations(common,2)):out |= c
            for u,v in ((x,y),(y,x)):
                for a,i,j in product(V,(1,2),(1,2)):
                    exact,full=flags.get((a,u,i,j),(False,False))
                    if may(i,a,v) and exact:out |= j
                    if full and at(a,v)==i:out |= 3-j
            return out
        nxt={e:v or force(*e) for e,v in t.items()}
        if nxt==t:return t
        t=nxt

if __name__=='__main__':
    for side in (0,-1,1):
        xs,t=read(side); u=complete(t,len(xs))
        assert 3 not in t.values() and 3 not in u.values()
        assert not any(len(colors:={u[e] for e in combinations(four,2)})==1 and 0 not in colors
                       for four in combinations(range(len(xs)),4))
        if side==0:
            assert all(u.values()); ref=xs,t
        else:
            assert [(x[0],y[0]) for x,y in xs]==[(x[0],y[0]) for x,y in ref[0]]
            assert all(not v or ref[1][e]==v for e,v in t.items())
        print(side,len(xs),Counter(t.values()),Counter(u.values()))
