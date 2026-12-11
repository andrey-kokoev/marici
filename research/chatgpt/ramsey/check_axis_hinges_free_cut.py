"""Readback fixes S; allow all R=(1,r), 0<r<1, in unit coordinates.
Joint ablation: all seven growing hinge subsets that omit the slanted side.
Use the exact affine/quadratic partition, not numerical samples of r.
"""
from itertools import combinations
from check_cut_germs import frame,complete
from check_cut_interval import F,partition,events,evalat


def geometry(arm):
    # The arithmetic chart has side length 2. Here 2r = 1-e.
    poly,flip=frame(arm)
    p,q,r,_,n=poly
    def axis(k,x):
        assert k!=1  # the varying slant is not the fixed-diagonal reflection
        return flip(k,x)
    return (p,q,r,((1,0),(2,0)),n),axis


def audit():
    for m in (1,2,3):
        for hs in combinations((0,2,3),m):
            kw=dict(geometry=geometry,hinges=hs)
            data=partition(events(**kw)); gaps=[]
            for (lo,x),(hi,_) in zip(data,data[1:]):
                probes=[(lo[1]+hi[0])/2]+([x] if x!=F(-1) else [])
                for e in probes:
                    sites,t=evalat(e,**kw); u=complete(t,len(sites))
                    gaps.append(sum(s==0 for s in u.values()))
            print(hs,'strata',len(gaps),'missing',min(gaps),'to',max(gaps))
            assert min(gaps)>0

if __name__=='__main__':audit()
