"""Check the two local obstructions directly against raw observations."""
from itertools import combinations
from check_slant_hinges_free_cut import X,exceptions,geom,observations,specialization,k


def check():
    hs=(0,1,2)
    v=specialization(next(f for f in exceptions(hs) if f.as_expr()==X**2-3))
    xs,t=observations(v,hs); _,generic=observations(k,hs)
    (p,q,r,s,n),g=geom(v)
    a,b,c,d,h=g(0,p),g(0,n),g(1,n),g(2,r),g(0,s)
    def pair(x,y):return tuple(sorted((xs.index(x),xs.index(y))))
    assert [e for e in t if t[e]!=generic[e]]==[pair(h,d)]
    assert generic[pair(h,d)]==0 and t[pair(h,d)]==1
    assert t[pair(r,d)]==0
    assert all(t[pair(x,y)]==1 for x,y in combinations((r,s,h,d),2) if {x,y}!={r,d})
    assert len({p,r,a,b,c,d})==6 and t[pair(p,r)]==2
    assert all(t[pair(x,y)]==2 for x in (p,r) for y in (a,b,c,d) if (x,y)!=(r,d))
    print('Both signs on R,D force a uniform four.')

if __name__=='__main__':check()
