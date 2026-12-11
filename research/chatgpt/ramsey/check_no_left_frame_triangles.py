"""Construct both +++ contradiction triangles from the ordered frame endpoints."""
from check_no_left_top_line_cells import geom,k,point,mirror_frame
from check_no_left_allplus_qtr import run as verify_signs

def reflect(x,a,b):
    v=tuple(t-s for s,t in zip(a,b));w=tuple(t-s for s,t in zip(a,x));h=sum(t*t for t in v);assert h
    z=2*sum(s*t for s,t in zip(w,v))/h
    return tuple(s+z*t-u for s,t,u in zip(a,v,w))

def construct(frame):
    (a,b),(c,e),(u,v)=frame
    fold=lambda x:reflect(x,a,c)
    s=fold(b);n=fold(e);slant=lambda x:reflect(x,c,s)
    assert slant(fold(u))==v
    return ((a,c,slant(a)),(u,b,v),slant(n),reflect(c,s,n))

def run():
    p,g=geom(k);xy=list(map(point,list(p)+[g(i,x) for i in range(3) for x in p]));frame=[(xy[i],xy[j]) for i,j in mirror_frame(p,g)]
    plus,minus,split,target=construct(frame)
    assert plus==tuple(xy[i] for i in (1,2,11));assert minus==tuple(xy[i] for i in (5,8,10));assert (split,target)==(xy[14],xy[17]);assert xy[1][0]==xy[2][0] and xy[2][1]-xy[1][1]==2-k
    verify_signs();print('Both triangles, split site, and target reconstructed from frame endpoints.')

if __name__=='__main__':run()
