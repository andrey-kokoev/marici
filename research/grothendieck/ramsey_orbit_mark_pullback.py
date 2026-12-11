"""Exact coefficients of S* and I* on permutation-averaged positive edge marks.
A pattern is a graph bit mask on ALL labels, including isolates. Coefficients are
constructed without enumerating parent or child fillings; exhaustive() is only a test.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,permutations
from math import comb
from ramsey_closed_graded_layer import edges,exhaustive


def subs(m):
    u=m
    while True:
        yield u
        if not u:return
        u=(u-1)&m


@lru_cache(None)
def pairs(n):return tuple((i,j) for j in range(n) for i in range(j))


def rename(g,order): # order lists old vertices in new order; may omit one vertex
    return sum(1<<k for k,(i,j) in enumerate(pairs(len(order))) if g&edges([order[i],order[j]]))


@lru_cache(None)
def orbit(n,g):return tuple(sorted({rename(g,p) for p in permutations(range(n))}))


@lru_cache(None)
def witnesses(n,k):return tuple((sum(1<<i for i in c),edges(c)) for c in combinations(range(n),k))


@lru_cache(None)
def forced(n,a,P,R):
    """Numerators for a fixed newest vertex of the output mark."""
    stay=Counter();inc=Counter();tri=witnesses(n,3)
    for s in range(1<<n):
        if s&R!=R:continue
        inside=edges(i for i in range(n) if s>>i&1)
        # inside must be negative. For stay, exclude every missed maximum.
        if inside&P:continue
        events=Counter({inside:1})
        for x,e in witnesses(n,a):
            if s&x or P&e:continue
            d=Counter()
            for u,w in events.items():d[u|e]-=w
            events.update(d);events=Counter({u:w for u,w in events.items() if w})
        for u in events.keys()|{inside}:
            sw=events[u];iw=int(u==inside)-sw
            for t in subs(u):
                g=P|t
                if any(g&e==e for _,e in tri):continue
                k=orbit(n,g)[0];sign=(-1)**t.bit_count();stay[k]+=sw*sign;inc[k]+=iw*sign
    return stay,inc


@lru_cache(None)
def pull(n,a,H):
    sums=[Counter(),Counter()]
    for v in range(n+1):
        old=[i for i in range(n+1) if i!=v];P=rename(H,old);R=sum(1<<j for j,i in enumerate(old) if H&edges([i,v]))
        for out,part in zip(sums,forced(n,a,P,R)):out.update(part)
    return tuple({k:Fraction(w,n+1) for k,w in s.items() if w} for s in sums)


@lru_cache(None)
def value(n,G,H):
    copies=orbit(n,H);return Fraction(sum(G&h==h for h in copies),len(copies))


def verify():
    # Include every named parent, not just populations uniform over labelings.
    tested=0
    for n in range(5):
        old=exhaustive(n);children=exhaustive(n+1);patterns={orbit(n+1,h)[0] for h in children};low=(1<<comb(n,2))-1
        for h in patterns:
            ref=Counter()
            for c,b in children.items():
                g=c&low;ref[g,b-old[g]]+=value(n+1,c,h)
            for g,a in old.items():
                for e,d in enumerate(pull(n,a,h)):
                    assert sum(w*value(n,g,k) for k,w in d.items())==ref[g,e];tested+=1
    print('direct parent/pattern/arrow checks',tested)
    # Independent two-step word test, with a nonempty final mark.
    n=3;G=edges([1,2]);a=2;H=edges([0,1])|edges([1,2]);four=exhaustive(4);five=exhaustive(5)
    for e in (0,1):
        for f in (0,1):
            row=Counter()
            for k,w in pull(n+1,a+e,H)[f].items():
                for t,z in pull(n,a,k)[e].items():row[t]+=w*z
            pred=sum(c*value(n,G,t) for t,c in row.items());actual=sum(value(5,g,H) for g,b in five.items() if g&7==G and four[g&63]==a+e and b==a+e+f);assert pred==actual
            print('word',e,f,'marked weight',pred)
    print('n=3 grade 2 empty mark, stay/increase',pull(3,2,0))

if __name__=='__main__':verify()
