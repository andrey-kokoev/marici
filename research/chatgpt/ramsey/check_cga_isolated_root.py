"""CGA root-row readout in a mark-adapted similarity frame. No graph queries.
Null coordinates are (e1,e2,no,ninf), no.ninf=-1. Fixed template dimensions
are from the given seed geometry, not inferred from the target coloring.
"""
from fractions import Fraction as F
from itertools import combinations
from check_relocated_root_row import predict,edge

P=(-1,0);Q=(1,0);shape=(P,Q,(1,1),(0,2),(-1,2))

def ip(x,y):return x[0]*y[0]+x[1]*y[1]-x[2]*y[3]-x[3]*y[2]
def lift(v):x,y=v;return x,y,1,F(x*x+y*y,2)
def line(nx,ny,p):return nx,ny,0,nx*p[0]+ny*p[1]
def side(p,s):return ip(lift(p),s)
def flip(p,s):
    x=lift(p);k=F(2*ip(x,s),ip(s,s));z=tuple(a-k*b for a,b in zip(x,s));assert z==lift(z[:2]);return z[:2]
axes=[line(a[1]-b[1],b[0]-a[0],a) for a,b in zip(shape[1:],shape[2:]+(P,))]

def canonical(x):
    if x in shape:return shape.index(x) in (1,4)
    hits=[(s,flip(x,s)) for s in axes if flip(x,s) in shape];assert len(hits)==1
    s,src=hits[0];pp=flip(P,s);dx,dy=pp[0]-P[0],pp[1]-P[1]
    if pp==P:return shape.index(src) in (1,4)
    if dy:return side(x,line(0,1,pp))==0
    return side(x,line(dx,dy,P))>0 and side(x,line(dx,dy,pp))<0

def root_read(x,p,q):
    dx,dy=q[0]-p[0],q[1]-p[1];hx,hy=x[0]-p[0],x[1]-p[1];n=dx*dx+dy*dy
    return canonical((-1+F(2*(dx*hx+dy*hy),n),abs(F(2*(dx*hy-dy*hx),n))))

if __name__=='__main__':
    live=set(shape)|{flip(p,s) for s in axes for p in shape};assert len(live)==17
    expected=predict(shape,0)
    for j in (-1,1):
        def place(p):x,y=p;return 7+2*x-j*3*y,-4+3*x+j*2*y
        for x in live-{P}:assert root_read(place(x),place(P),place(Q))==expected[edge(P,x)]
    print('16 root entries match the audited reader; two similarity placements, opposite handedness')
    for k,s in enumerate(axes):
        new={flip(p,s) for p in shape}-set(shape);assert all([i for i,t in enumerate(axes) if flip(x,t) in shape]==[k] for x in new)
    print('mirror recovered uniquely for all 12 outside sites')
