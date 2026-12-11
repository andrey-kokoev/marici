"""Separate observation-only readout from compatibility with the fixed prefix."""
from fractions import Fraction as F
from itertools import product
from check_no_left_strip_classes import SITES,rows,data,feasible
from check_no_left_pga_top_strip import point,join,geom

def offsets(v):
    p,g=geom(v);a,b,c=join(point(g(2,p[1])),point(g(0,p[0])))
    def side(x):
        u,w=point(x);return a*u+b*w+c
    scale=side(g(0,p[4]));assert scale
    return tuple(side(g(h,p[i]))/scale for h,i in ((0,0),(0,3),(0,4),(1,0),(1,1)))

def run():
    raw=rows();fixed=data()
    for i,k in ((0,F(1)),(6,F(7,4))):
        ds=offsets(k);sg=tuple(1 if d>=F(1,2) or d < -1 else 2 for d in ds)
        _,ns,t,_=raw[i];assert all(not t[x,16] for x in SITES);assert feasible(ns,t,sg)
        print(k,ds,sg,'fixed prefix:',feasible(*fixed[i],sg))
    for i in (0,6,12):
        ns,t=fixed[i];assert not t[5,16] and not t[8,16]
        choices=[s for s in product((1,2),repeat=2) if feasible(ns,t,s+(0,0,0))];assert choices==([(2,2)] if i==6 else [(2,1)]);print(i,choices)

if __name__=='__main__':run()
