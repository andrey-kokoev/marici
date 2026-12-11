"""Exhaust the open interval -1<e=2t-1<1 by exact predicate boundaries.
No floating point. An irrational root is (a,b,c,sign) of a primitive
irreducible quadratic a*e²+b*e+c with a>0. All point coordinates are affine.
"""
from fractions import Fraction as F
from math import gcd,isqrt
from itertools import combinations,product
from collections import Counter
from check_cut_germs import frame,read,complete,sub,dot,diff


def roots(poly):
    c,b,a=(*poly,0) if len(poly)==2 else poly
    if not a:return {F(-c,b)} if b else set()
    g=gcd(a,gcd(b,c))*(1 if a>0 else -1); a,b,c=a//g,b//g,c//g
    d=b*b-4*a*c
    if d<0:return set()
    s=isqrt(d)
    if s*s==d:return {F(-b+i*s,2*a) for i in (-1,1)}
    return {(a,b,c,i) for i in (-1,1)}


def bounds(x,k):
    if isinstance(x,F):return x,x
    a,b,c,i=x; h=2**k; j=isqrt((b*b-4*a*c)*h*h)
    ends=[F(-b*h+i*u,2*a*h) for u in (j,j+1)]
    return min(ends),max(ends)


def events(geometry=frame, hinges=(0,1,2,3)):
    poly,flip=geometry((1,-1)); p,q=poly[:2]; events=set()
    live=set(poly)|{flip(k,x) for k,x in product(hinges,poly)}
    def same(x,y):
        d=diff(x,y); nz=[v for v in d if any(v)]
        if nz:events.update(set.intersection(*(roots(v) for v in nz)))
    for x,y in combinations(live,2):
        same(x,y); d=diff(x,y); events.update(roots(sub(dot(d,d),(4,0,0))))
    # Check all contiguous words, even prefixes that may fail the live test.
    for i in range(len(hinges)):
        a,b=p,q
        for j in range(i,len(hinges)):
            a,b=flip(hinges[j],a),flip(hinges[j],b)
            for z in live:same(a,z);same(b,z)
            for x in live:
                y=x
                for k in reversed(hinges[i:j+1]):y=flip(k,y)
                for z in poly:same(y,z)
    # A one-letter inverse above also covers the source tests of the hinge
    # and root reads. All further hinge comparisons are between seed sites.
    for k,x in product(hinges,live):
        b=flip(k,p); same(b,p)
        events.update(roots(sub(b[1],p[1]))|roots(sub(b[1],x[1])))
        for u,v in [(diff(b,p),diff(x,p)),(diff(p,b),diff(x,b))]:
            events.update(roots(dot(u,v)))
    return events


def evalat(x, **kw):
    if isinstance(x,F):return read(0,arm=(1-x,0),**kw)
    a,b,c,_=x
    def rem(poly):
        z,y,w=poly;return a*z-w*c,a*y-w*b
    # At an irrational parameter, distinct rational affine coordinates never
    # collide. For a nonconstant linear remainder compare its root exactly.
    def positive(poly):
        z,y=rem(poly)
        if not y:return z>0
        cutoff=F(-z,y); k=8
        while True:
            l,r=bounds(x,k)
            if r<=cutoff:return y<0
            if l>=cutoff:return y>0
            k*=2
    return read(1,unit=lambda d:rem(sub(d,(4,0,0)))==(0,0),positive=positive,**kw)


def partition(critical):
    pts=critical|{F(-1),F(1)}; k=8
    while True:
        data=sorted((bounds(x,k),x) for x in pts)
        if all(a[0][1]<b[0][0] for a,b in zip(data,data[1:])):break
        k*=2
    return data[next(i for i,(_,x) in enumerate(data) if x==-1):next(i for i,(_,x) in enumerate(data) if x==1)+1]

def audit():
    data=partition(events())
    groups=Counter(); winners=[]; memory={}
    def test(x,label):
        xs,t=evalat(x); key=(len(xs),tuple(t.values()))
        if key not in memory:
            u=complete(t,len(xs)); bad=any(all(u[e]==c for e in combinations(f,2)) for f in combinations(range(len(xs)),4) for c in (1,2))
            memory[key]=(Counter(u.values()),bad)
        counts,bad=memory[key]; groups[label,len(xs),counts[0],counts[3],bad]+=1
        if counts[3]:print('conflicting parameter e:',x)
        if not(counts[0] or counts[3] or bad):winners.append((label,x))
    for (lr,x),(rl,y) in zip(data,data[1:]):
        if x!=-1:test(x,'point')
        test((lr[1]+rl[0])/2,'interval')
    print('interior events:',[x for _,x in data[1:-1]])
    print('(stratum, sites, missing, conflicts, uniform four):',groups)
    print('complete and legal:',winners)
    assert winners==[('point',F(0))]

if __name__=='__main__':audit()
