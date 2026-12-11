"""A cut-sensitive PGA read for the right images on the line tQ--gP."""
from check_no_left_cross_fan import cross_rows,FILE,verify
from check_hinge_pivots import family
from check_no_left_pga_top_strip import point,join,sq,geom,k


def metric(p,g):
    a=point(g(2,p[1]));b=point(g(0,p[0]));A,B,C=join(a,b)
    length=sq(a,b);hit=sq(point(p[1]),point(p[2]))==sq(point(p[3]),point(p[4])) or sq(point(g(0,p[4])),point(g(1,p[0])))==sq(point(p[0]),point(p[1]))
    out={}
    for i in (0,3,4):
        x,y=point(g(0,p[i]))
        if A*x+B*y+C:continue
        along=(x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]);assert along*(2 if i==3 else 1)==length
        out[5+i,16]=1 if hit and 2*along==length else 2
    assert set(out)=={(5,16),(8,16)};return out

def run():
    p,g=geom(k);gap=sq(point(g(0,p[4])),point(g(1,p[0])))-sq(point(p[0]),point(p[1]));print('Marked-distance residual:',gap)
    rs=cross_rows();positive=[]
    for i,((out,(row,n,_)),(_,ns,t,_)) in enumerate(zip(family((0,1,2),tag=metric),rs,strict=True)):
        assert len(ns)==n
        for e,v in out.items():
            if t.get(e)==0:
                t[e]=v
                if v==1:positive.append((i,e))
    assert positive==[(0,(8,16)),(12,(8,16))];verify(rs,FILE,False);print('All 16 classes pass; positive assignments:',positive)

if __name__=='__main__':run()
