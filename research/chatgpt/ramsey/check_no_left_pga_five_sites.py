"""A line-frame read of the five tQ signs. No earlier assigned sign is an input."""
from check_no_left_pga_top_strip import geom,k,point,join,sq
from check_no_left_cross_fan import cross_rows,verify,FILE
from check_hinge_pivots import family


def frame(p,g):
    a=point(g(2,p[1]));b=point(g(0,p[0]));A,B,C=join(a,b);L=lambda x:A*x[0]+B*x[1]+C
    delta=lambda x:sum((y-z)*(w-z) for y,w,z in zip(x,b,a))/sq(a,b)
    sites={5+i:point(g(0,p[i])) for i in (0,3,4)};sites.update({10+i:point(g(1,p[i])) for i in (0,1)})
    return sites,{j:(L(x)/L(sites[9]),delta(x)) for j,x in sites.items()}

def audit_order():
    _,f=frame(*geom(k));den=5*(1+k*k)
    # Increasing along-line order of the two slanted sites for 0<k<2.
    # Numerator 1+k*(4-k) is positive throughout the interval.
    assert f[11][1]-f[10][1]==(1+k*(4-k))/den
    assert f[5]==(0,1) and f[8][0]==0 and f[8][1]*2==1 and f[9][0]==1

def metric(p,g):
    sites,coords=frame(p,g);one=sq(point(p[0]),point(p[1]));same=sq(point(p[1]),point(p[2]))==sq(point(p[3]),point(p[4]))
    hits={j for j in (5,8,9) if sq(sites[j],sites[10])==one};assert len(hits)+int(same)<=1
    end=any(bool(coords[j][0]) for j in hits);line=bool(hits) and not end
    return {**{(j,16):1 if u or (2*l==coords[5][1] and (same or end)) else 2 for j,(u,l) in coords.items() if j in (5,8,9)},
            (10,16):2 if same or hits else 1,(11,16):1 if line else 2}

def run():
    audit_order();rs=cross_rows();count=0
    for (vals,(_,n,_)),(_,ns,t,_) in zip(family((0,1,2),tag=metric),rs,strict=True):
        assert n==len(ns)
        for e,v in vals.items():
            if t.get(e)==0:t[e]=v;count+=1
    verify(rs,FILE,False);print(count,'missing signs filled; all 16 classes pass.')

if __name__=='__main__':run()
