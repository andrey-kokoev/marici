"""One search-free meet/projection step, in the marked-midpoint frame."""
from fractions import Fraction as F
from itertools import combinations


def join(p, q):
    x,y=p; u,v=q
    return y-v,u-x,u*y-v*x   # ax+by=c


def meet(l,m):
    a,b,c=l; u,v,w=m; d=a*v-b*u
    if d:return F(c*v-b*w,d), F(a*w-c*u,d)


def foot(p,l):
    x,y=p; a,b,c=l; t=F(a*x+b*y-c,a*a+b*b)
    return x-a*t,y-b*t


def red(p,q,sites):
    # Signed projection: (p-z) projected onto the direction (q-z).
    return all(sum((x-t)*(y-t) for x,y,t in zip(p,q,z))>0
               for z in sites if z!=p and z!=q)


if __name__=='__main__':
    v=((-1,0),(1,0),(1,1),(0,2),(-1,2))
    assert all(red(v[i],v[j],v)==(j-i in (1,4)) for i,j in combinations(range(5),2))
    ls=[join(v[i-1],v[i]) for i in range(5)]
    meets={p for l,m in combinations(ls,2) if (p:=meet(l,m)) is not None}
    sites={foot(p,l) for p in meets for l in ls}
    assert len(meets)==8 and len(sites)==15 and set(v)<=sites
    assert all((-1,y) in sites for y in range(4))
    assert (0,0) in sites and not red(v[0],v[1],sites)
    print('seed colors: 10/10; finite meets:',len(meets),'projected sites:',len(sites),
          'retained marked edge:',red(v[0],v[1],sites))
