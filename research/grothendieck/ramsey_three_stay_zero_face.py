"""Compute the distinct-cut part of the X=0 boundary operator by cap expansion.
Coordinates x,y,z; polynomials are sparse ordinary monomials.
"""
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
from functools import lru_cache
from math import prod


def mul(p,q):
    out=Counter()
    for a,v in p.items():
        for b,w in q.items():out[tuple(i+j for i,j in zip(a,b))]+=v*w
    return {a:v for a,v in out.items() if v}

one={(0,0,0):1};bins=({(1,0,0):1},{(1,0,0):-1,(0,1,0):1},{(0,1,0):-1,(0,0,1):1},{(0,0,1):-1})

@lru_cache(None)
def weight(places):
    p=one
    for s in places:p=mul(p,bins[s])
    return p


def events(ct,s):
    active=[i for i,v in enumerate(ct) if v<=s]
    if len(active)<=s:return [(1,())]
    opts=[(s,active[r],s-r) for r in range(s+1)]
    return [((-1)**(k.bit_count()+1),tuple(e for i,e in enumerate(opts) if k>>i&1)) for k in range(1,1<<len(opts))]


def operator(mode='zero'):
    out=defaultdict(Counter)
    for ct in product(range(4),repeat=3):
        for choices in product(*(events(ct,s) for s in range(3))):
            ev=sum((e for _,e in choices),());sign=choices[0][0]*choices[1][0]*choices[2][0]
            L=tuple(max((s+1 for s,t,h in ev if t<=j),default=0) for j in range(3))
            if not {'all':True, 'zero':0==L[0]<L[1]<L[2], 'left':0<L[0]==L[1]<L[2], 'right':0<L[0]<L[1]==L[2], 'corner':0==L[0]<L[1]==L[2]}[mode]:continue
            for a,b,c in product(range(3),repeat=3):
                if any(sum(e for e,l in zip((a,b,c)[t:],L[t:]) if l==s+1)>h for s,t,h in ev):continue
                for A,B,C in product(product(range(L[0]),repeat=a),product(range(L[1]),repeat=b),product(range(L[2]),repeat=c)):
                    if any(sum(v<=s for v in C)+(sum(v<=s for v in B) if t<=1 else 0)+(sum(v<=s for v in A) if t==0 else 0)>h for s,t,h in ev):continue
                    for k,w in weight(tuple(sorted(ct+A+B+C))).items():out[L,a,b,c][k]+=sign*w
    return {k:{a:v for a,v in p.items() if v} for k,p in out.items() if any(p.values())}

def check_modes():
    zero=operator();left=operator('left');right=operator('right');corner=operator('corner')
    assert zero=={((0,1,2),0,0,0):{(1,1,1):-1},((0,1,3),0,0,0):{(1,1,1):-1,(1,0,2):1},((0,2,3),0,0,0):{(1,1,1):-1,(0,2,1):1}}
    assert {k:v for k,v in left.items() if any(k[1:])}=={((2,2,3),0,1,0):{(3,0,1):1,(2,1,1):-2,(0,3,1):1}}
    assert all(sum(k[1:])<=1 for k in right|corner)


def check_density():
    from ramsey_three_stay_interior import density
    for p,q,r in ((0,0,0),(0,0,1),(0,1,0),(1,0,0),(0,0,3),(2,1,0)):
        # P=(Y-X)(Z-Y)^2 X^p Y^q Z^r
        P=mul(mul(bins[1],mul(bins[2],bins[2])),{(p,q,r):1});K=Counter(P)
        for (a,b,c),v in P.items():
            if a==0:
                for key in ((b,c,0),(b,0,c),(0,b,c)):K[key]-=v
            if b:
                k=a+b-1;K[1,k,c]+=2*b*v
                if k:K[2,k-1,c]-=b*v
        for cuts in ((1,3,7),(2,4,5)):
            actual=sum(v*density(a,b,c,cuts) for (a,b,c),v in P.items() if c and b+c>=2)
            expected=(-1)**(p+q+r+4)*sum(v*prod((i+1)*t**i for i,t in zip(k,cuts)) for k,v in K.items());assert actual==expected,(actual,expected)

if __name__=='__main__':
    check_modes();check_density();print('cut modes and six independent order-density examples passed')
