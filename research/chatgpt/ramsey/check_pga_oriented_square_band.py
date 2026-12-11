"""PGA read of the marked square band. Use exact homogeneous area brackets
in a complex affine chart (a constant imaginary factor cancels)."""
from itertools import combinations
from check_first_pga_pentagon_center import elem,sub,mul,conj
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band,Frame,lift


def bracket(p,q,r):
    t=mul(conj(sub(q,p)),sub(r,p));return sub(t,conj(t))


def audit():
    seed,_=two_arm_step(initial_pair());pent=set(range(len(seed)))
    for a,ns in enumerate(seed):
        for h in ns:
            cycle=[a,h]
            while len(cycle)<5:
                v,=seed[cycle[-1]]-{cycle[-2]};cycle.append(v)
            _,_,n,b,w=cycle;g,_,_=shared_square(seed,(a,h));C={v for v,r in enumerate(g) if len(r)==3};U=set(range(len(g)))-C
            x,=C-pent;mate={c:next(iter(g[c]&U)) for c in C};old=select_band(g,(a,h),pent);ref,_=lift(g,old,(3,5))
            for mirror in (False,True):
                P={v:elem([0]*i+[1]) for i,v in enumerate(cycle)}
                if mirror:P={v:conj(p) for v,p in P.items()}
                axis=mul(P[h],P[n]);assert mul(axis,conj(P[a]))==P[b] and mul(axis,conj(P[w]))==P[w]
                P[x]=sub(P[a],sub(P[w],P[b]));turn=bracket(P[a],P[h],P[n]);assert turn!=elem([])
                band={}
                for c in C:
                    ds=g[c]&C;opp,=C-ds-{c}
                    d,=[j for j in ds if bracket(P[next(iter(ds-{j}))],P[c],P[j])==turn]
                    band[c]={mate[opp],mate[d]}
                assert band==old.band
                out,tr=lift(g,Frame(C,U,band),(3,5));assert out==ref and len(tr.forced)==10
    print('10 marks x 2 chart orientations: reflection, all four bracket-selected rows and complete signed fill agree')

if __name__=='__main__':audit()
