"""Source-defined pole closure family. Dyadic slicing below is a nonuniqueness
experiment, not a search-free choice of a root or an exhaustive root count."""
from itertools import combinations, product
from math import sqrt, isfinite
from fractions import Fraction
from mpmath import iv
from check_forward_spatial_pole_gate import gate,sq
from check_local_square_double_return_36 import forward,root,one,backward,certify


def frame():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}; mark=(0,1)
    g,tag=forward(seed,mark,None); b,w,a=root(g,mark,tag)
    corners=(b,w,a,one((g[a]&g[b])-{w})); spoke=[one(g[c]-set(corners)) for c in corners]
    rows=[sorted((c,spoke[(j+1)%4],spoke[(j+2)%4])) for j,c in enumerate(corners)]
    return g,tag,mark,rows


def scalar(f,x):
    try:return f(float(x),sqrt)[0]
    except (ValueError,ZeroDivisionError):return float('nan')


def bound(x):return iv.mpf(x.numerator)/x.denominator


def verify(f,a,b,g,tag,m,rows):
    A,B=bound(a),bound(b);T=iv.mpf([A.a,B.b]); r,P=f(T,iv.sqrt)
    if not(abs(r)<1 and f(A,iv.sqrt)[0]*f(B,iv.sqrt)[0]<0):return
    # Nonzero finite divisions and real square roots on the entire interval
    # are needed for continuity. An interval non-edge must exclude 1.
    G={i:set() for i in range(13)}; prescribed={(i,j) for i in g for j in g[i] if i<j}
    prescribed.update((i,9+k) for k,row in enumerate(rows) for i in [8,*row])
    for i,j in combinations(G,2):
        d=sq(P[i],P[j]);
        if not(0<d and d<100):return
        if (i,j) in prescribed:
            if not 1 in d:return
            G[i].add(j);G[j].add(i)
        elif not(d<1 or d>1):return
    certify(g,G,5);assert backward(G,m,tag)==(g,tag)
    return sq(P[4],P[6])  # old witness W to new square closer X, both marked


def audit():
    iv.dps=45;g,tag,m,rows=frame();seen=[]
    for polarity,mask in product((1,-1),range(16)):
        def f(x,s):return gate(x,s,rows,polarity,mask)
        a=Fraction(-2);u=scalar(f,a)
        for j in range(-127,129):
            b=Fraction(j,64);v=scalar(f,b)
            if isfinite(u*v) and u*v<0:
                lo,hi=a,b
                for _ in range(32):
                    mid=(lo+hi)/2
                    if scalar(f,lo)*scalar(f,mid)<=0:hi=mid
                    else:lo=mid
                try:d=verify(f,lo,hi,g,tag,m,rows)
                except (ValueError,ZeroDivisionError):d=None
                if d is not None and all(d<q or q<d for q in seen):
                    seen.append(d); print('polarity, mask:',polarity,mask,'hinge:',float(lo),float(hi),'WX squared:',d)
                    if len(seen)==2:return
            a,u=b,v
    raise AssertionError('did not separate two certified marked placements')

if __name__=='__main__':audit()
