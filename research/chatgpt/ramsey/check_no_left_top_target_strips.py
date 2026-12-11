"""Choose the top reader by distances to the two matched joins, not a site label."""
from check_no_left_top_line_cells import geom,k,point,join,mirror_frame,run
from check_no_left_top_regions import positive


def offsets(p,g):
    sites=list(map(point,list(p)+[g(h,q) for h in range(3) for q in p]));frame=mirror_frame(p,g)
    def read(edge,y):
        a,b,c=join(*(sites[x] for x in edge));u,v=sites[y];return (a*u+b*v+c)/(a*a+b*b)
    return [tuple(read(e,y) for e in frame[:2]) for y in (15,16,17)]

def run_check():
    p,g=geom(k);rho=offsets(p,g);D=k*k+4
    # Each offset is positive for 0<k<2. Check the exact gaps from one.
    gaps=[(3/ (k**0*5),k*(4-k)/D),(-1/(k**0*5),k*(2-k)/D),((k-3)/5,-(2-k)**2/D)]
    for pair,gs in zip(rho,gaps,strict=True):assert all(x-1==z for x,z in zip(pair,gs))
    # Use a rational interior point to read the constant sign on the interval.
    above=lambda r:r.as_expr().subs('k',1)>1
    strips=[tuple(bool(above(r)) for r in pair) for pair in rho];assert strips==[(True,True),(False,True),(False,False)]
    def reader(j,tag,a,b,c):
        outside_first,outside_second=strips[j-15]
        if outside_first:return positive(15,tag,a,b,c)
        assert not outside_second # only tP and tR are tested by this region verifier
        return positive(17,tag,a,b,c)
    run(False,True,reader);print('Target strip signatures (outside=1): 11, 01, 00.')

if __name__=='__main__':run_check()
