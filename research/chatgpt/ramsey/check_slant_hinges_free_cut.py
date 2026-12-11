"""Exact joint ablation for the seven proper subsets containing the slant.
Requires SymPy. k=2(1-r) ranges over (0,2). Coordinates use side length 2.
All coordinates are rational functions of k with no poles on this interval.
Enumerate equality exceptions symbolically, then specialize in the exact
residue field of each irreducible factor having a real root in (0,2).
"""
from functools import lru_cache
from itertools import combinations,product
from collections import Counter
from sympy import QQ, Poly, symbols
from sympy.polys.fields import field
from sympy.polys.agca.extensions import MonogenicFiniteExtension
from check_cut_germs import read,complete

K,k=field('k',QQ); X=symbols('k')


def geom(v):
    # read() expects each coordinate as (constant,slope); use exact scalar
    # coefficients, with zero slope, including for the transcendental input.
    one=v**0; z=one-one
    P=lambda a,b:((a,z),(b,z))
    poly=(P(z,z),P(2*one,z),P(2*one,2-v),P(one,2*one),P(z,2*one))
    d=1+v*v
    @lru_cache(None)
    def flip(h,x):
        (a,_),(b,_)=x
        if h==0:return P(4-a,b)
        if h==2:return P(a,4-b)
        if h==3:return P(-a,b)
        t=2*(2+v-v*a-b)/d
        return P(a+v*t,b+t)
    return poly,flip


def exceptions(hs):
    poly,flip=geom(k); p,q=poly[:2]; live=set(poly)|{flip(h,x) for h,x in product(hs,poly)}
    polys=set()
    def track(n):
        if n.degree()>0:polys.add(n.monic())
    def same(x,y):
        f=(x[0][0]-y[0][0]).numer; g=(x[1][0]-y[1][0]).numer
        if f or g:track(f.gcd(g))
    for a,b in combinations(live,2):
        same(a,b); dx=a[0][0]-b[0][0]; dy=a[1][0]-b[1][0]
        track((dx*dx+dy*dy-4).numer)
    for i in range(len(hs)):
        a,b=p,q
        for j in range(i,len(hs)):
            a,b=flip(hs[j],a),flip(hs[j],b)
            for u in live:same(a,u);same(b,u)
            for u in live:
                y=u
                for h in reversed(hs[i:j+1]):y=flip(h,y)
                for w in poly:same(y,w)
    for h,u in product(hs,live):
        b=flip(h,p);same(b,p);track(b[1][0].numer);track((b[1][0]-u[1][0]).numer)
    # The only strict inequality in read is the strip on the right mirror.
    # It is tested only on a reflected seed vertex: x is 4,3 or 2 there.
    return {Poly(f.as_expr(),X,domain=QQ).monic() for n in polys for f,_ in n.factor_list()[1]}


@lru_cache(None)
def specialization(f):
    if not f.count_roots(0,2):return None
    if f.degree()==1:
        a=-f.nth(0)/f.nth(1)
        return QQ.convert(a) if 0<a<2 else None
    return MonogenicFiniteExtension(f).generator


def observations(v,hs):
    # Values in the right-mirror strip are constants. Verify this without
    # imposing an ordering on an abstract algebraic number field.
    one=v**0
    def positive(d):
        for i in (0,4,8,12,16):
            if d[0]==i*one:return i>0
        raise AssertionError(('unexpected strip dot product',d))
    return read(0,geometry=lambda _:geom(v),hinges=hs,positive=positive,
                unit=lambda d:d[0]==4*one)


def run(v,hs):
    xs,t=observations(v,hs)
    u=complete(t,len(xs)); return Counter(u.values())


def audit():
    for size in range(3):
        for axes in combinations((0,2,3),size):
            hs=tuple(sorted((1,)+axes)); cases=[('generic',run(k,hs))]
            for f in sorted(exceptions(hs),key=str):
                v=specialization(f)
                if v is not None:cases.append((str(f.as_expr()),run(v,hs)))
            gaps=[v[0] for _,v in cases]; print(hs,'generic missing',gaps[0],
                'exceptional factors',len(cases)-1,'minimum missing',min(gaps),flush=True)
            assert all(v[0] or v[3] for _,v in cases)

if __name__=='__main__':audit()
