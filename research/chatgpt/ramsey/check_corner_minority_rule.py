"""Read corner polarity from capacities; do not take a target in the reader."""
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band,lift


def recover(g,h):
    old=set(range(len(g)));new=set(range(len(h)))-old;C={v for v in old if len(g[v])==3};U=old-C
    pole,=[v for v in new if not h[v]&C];arms=h[pole]&new
    out={};ks=set()
    for v in arms:
        B=h[v]&U;assert len(B)==2
        k=len(h[v]&old)-len(B);ks.add(k)
        yes=h[v]&C;no=C-yes;unique,=[s for s in (yes,no) if len(s)==1];c,=unique
        assert c not in out;out[c]=B
    assert set(out)==C;return ks,out


def audit():
    seed,_=two_arm_step(initial_pair())
    for target in ((3,5),(4,4)):
        for a,ns in enumerate(seed):
            for b in ns:
                g,_,_=shared_square(seed,(a,b));frame=select_band(g,(a,b),set(range(5)))
                h,_=lift(g,frame,target);ks,band=recover(g,h);assert band==frame.band
        print(target,'corner contact count',ks,'same band recovered for all ten marks')

if __name__=='__main__':audit()
