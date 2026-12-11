"""History-free cut and regrowth of reflected sites. No SAT or output chart.
Exact rational coordinates; missing colors are absent (not blue).
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from check_meet_project_step import join, meet, foot


def edge(p,q): return tuple(sorted((p,q)))
def delta(p,q): return p[0]-q[0],p[1]-q[1]
def dot(x,y): return x[0]*y[0]+x[1]*y[1]
def perp(d): return -d[1],d[0]
def mid(p,q): return tuple(F(x+y,2) for x,y in zip(p,q))
def through(n,p): return *n,dot(n,p)
def norm2(p,q): return dot(delta(p,q),delta(p,q))
def require(b,msg):
    if not b: raise ValueError(msg)

@dataclass
class State:
    sites: frozenset
    mark: tuple
    colors: dict


def cycle(g):
    p,q=g.mark; order=[p,q]
    while len(order)<len(g.sites):
        ns=[v for v in g.sites-set(order) if g.colors[edge(order[-1],v)]]
        require(len(ns)==1,'boundary is not unique');order.append(ns[0])
    require(g.colors[edge(order[-1],p)],'open boundary')
    return tuple(order)


def grow(g):
    v=cycle(g); p,q=g.mark
    axes=[join(v[i],v[(i+1)%len(v)]) for i in range(1,len(v))]
    def flip(c,l):return tuple(tuple(2*f-u for f,u in zip(foot(x,l),x)) for x in c)
    copies=[v]+[flip(v,l) for l in axes];live=frozenset(x for c in copies for x in c); colors={}
    def put(x,y,b):require(colors.setdefault(edge(x,y),b)==b,'color conflict')
    def paint(c):
        for i,j in combinations(range(len(c)),2):
            if c[i] in live and c[j] in live:put(c[i],c[j],g.colors[edge(v[i],v[j])])
    for c in copies:paint(c)
    for i,c in enumerate(copies[1:]):
        for l in axes[i+1:]:
            c=flip(c,l)
            if not set(c[:2])<=live:break
            paint(c)
    for x,y in combinations(live,2):
        if norm2(x,y)==norm2(p,q):put(x,y,g.colors[edge(p,q)])
    return State(live,(p,q),colors)


def read_sites(live,mark):
    p,q=mark;d=delta(q,p);n=perp(d)
    require(p!=q and p in live and q in live,'invalid mark')
    heights={dot(n,delta(x,p)) for x in live}-{0}
    require(heights and (min(heights)>0 or max(heights)<0),'no unique occupied side')
    def nearest(end):
        pts=[x for x in live if x!=end and dot(d,delta(x,end))==0]
        require(pts,'empty perpendicular');return min(pts,key=lambda x:norm2(x,end))
    a=nearest(p); r=nearest(q)
    s=meet(through(d,mid(p,q)),through(n,a))
    out=frozenset((p,q,r,s,a));require(len(out)==5 and out<=live,'missing inferred site')
    return out


def cut(g):
    live=read_sites(g.sites,g.mark)  # No colors passed to the geometric reader.
    return State(live,g.mark,{edge(a,b):g.colors[edge(a,b)] for a,b in combinations(live,2)})


def seed(v):
    return State(frozenset(v),v[:2],{edge(v[i],v[j]):j-i in (1,4) for i,j in combinations(range(5),2)})


if __name__=='__main__':
    v=((-1,0),(1,0),(1,1),(0,2),(-1,2)); cases=0
    for u,t,ox,oy in [(1,0,0,0),(0,1,4,7),(3,4,-13,17),(F(-2,3),F(4,7),F(1,5),F(-1,9))]:
        for sign in (-1,1):
            g=seed(tuple((ox+u*x-sign*t*y,oy+t*x+sign*u*y) for x,y in v))
            h=grow(g); require((len(h.sites),len(h.colors))==(17,51),'unexpected output')
            for _ in range(2):
                recovered=cut(h); assert recovered==g
                rebuilt=grow(recovered); assert rebuilt==h
                h=rebuilt
            cases+=1
    print(f'{cases} placements; two cuts and two regrowths each; exact equality of sites, mark and all defined colors')
