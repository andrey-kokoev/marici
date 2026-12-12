"""Reflection trial, not the frontier chain. True is Y. The peak color writer uses modulus 17."""
from fractions import Fraction
from itertools import combinations


def H(c, x):
    return tuple(2*a-b for a,b in zip(c,x))


def key(x,y): return frozenset((x,y))


def audit(xs,e,y,n):
    assert len(xs)==len(set(xs)) and len(e)==len(xs)*(len(xs)-1)//2
    for size,color in [(y,True),(n,False)]:
        assert not any(all(e[key(a,b)]==color for a,b in combinations(s,2)) for s in combinations(xs,size))


def trial(side,c=None):
    xs=[(0,0),(0,-2),(1,-2),(2,-2),(2,0)]
    r=xs[0]
    e={key(x,y): (side if (j-i)%5 in (1,4) else not side)
       for (i,x),(j,y) in combinations(enumerate(xs),2)}
    audit(xs,e,3,3)
    if c is None:
        h=xs[1]  # A is the translated copy of r, by construction of the row.
        c=e[key(r,h)]
    else:
        h=next(x for x in xs[1:] if e[key(r,x)]==c)
    def mirror(x):  # hinge line passes through origin
        t=Fraction(2*sum(a*b for a,b in zip(x,h)),sum(a*a for a in h))
        return tuple(t*a-b for a,b in zip(h,x))
    moving=[x for x in xs if mirror(x) not in xs]
    for x in moving:
        for y in xs:
            if x==y: color=sum(not e[key(a,b)] for a,b in combinations((r,h,x),2))%2==0
            elif y in (r,h): color=e[key(y,x)]
            else: color=not e[key(y,x)]
            e[key(y,mirror(x))]=color
    for x,y in combinations(moving,2): e[key(mirror(x),mirror(y))]=e[key(x,y)]
    eight=xs+list(map(mirror,moving)); audit(eight,e,3 if c else 4,4 if c else 3)
    walk=[r]; rest=xs[1:]
    while rest:
        v=next(x for x in rest if e[key(walk[-1],x)]==c);walk.append(v);rest.remove(v)
    ring=[r,*reversed(walk[2:]),h,*map(mirror,walk[2:])]
    f=max(ring,key=lambda x:sum(a*a for a in x)); p=H(f,r)
    images=[H(p,x) for x in ring]; peak=eight+[p]+images
    ks=[2**i%17 for i in range(8)]; labels=dict(zip(ring+[p]+images,ks+[0]+[(ks[i]+ks[(i+1)%8])%17 for i in range(8)]))
    def gap(a,b): return min((labels[a]-labels[b])%17,(labels[b]-labels[a])%17)
    by_gap={}
    for a,b in combinations(ring,2): assert by_gap.setdefault(gap(a,b),e[key(a,b)])==e[key(a,b)]
    for a,b in combinations(peak,2): e.setdefault(key(a,b),by_gap[gap(a,b)])
    audit(peak,e,4,4)
    print('side',side,'hinge class',c,'hinge',h,'pole',tuple(map(str,p)), 'passed 5 -> 8 -> 17')
    return peak,e,labels


if __name__=='__main__':
    for side in (True,False):
        for c in (True,False): trial(side,c)
