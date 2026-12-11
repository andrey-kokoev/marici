"""Seed-relative metric PGA delta. The centre tag is not a circumcentre constraint.
Use dual planar PGA: (A,B,C) denotes Ax+By+C=0, (x,y,z) a point
bivector in the dual basis. Cross products implement point join and line meet.
Only the audit reads the independent incidence writer. Numerical regression.
"""
from itertools import combinations
from math import cos, sin, pi, sqrt


def join(p,q):
    return (p.imag-q.imag,q.real-p.real,p.real*q.imag-p.imag*q.real)


def meet(l,m):
    a,b,c=l; d,e,f=m
    return complex(b*f-c*e,c*d-a*f)/(a*e-b*d)


def seed_delta(P,turn):
    b,w,a=(P[v] for v in turn)
    # Reflect w through the midpoint of a,b (a half-turn motor).
    x=a+b-w
    s=abs(w-a); u=(w-x)/abs(w-x)
    p=x+s*u
    # Intersect the perpendicular bisector of pw with the side-length
    # circle about p. Use the side of xw containing the marked tail.
    normal=1j*u
    if ((a-w)*normal.conjugate()).real<0: normal=-normal
    y=(p+w)/2+normal*sqrt(s*s-abs(p-w)**2/4)
    return x,join(p,y)  # grade 2 and grade 1 of one multivector


def decode(P,turn,D):
    _,w,_=(P[v] for v in turn); x,line=D
    p=meet(join(x,w),line); mid=(p+w)/2
    y=meet(line,join(mid,mid+1j*(w-p)))
    return p,x,y


def audit():
    from check_frontier_local_writes import frontier,write_step
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    worst=float('inf'); count=0
    for a in g:
        for h in g[a]:
            turn,=frontier(g,(a,h),None)
            for mirror in (-1,1):
                P={i:complex(3,-5)+2.7*complex(cos(.31+mirror*2*pi*i/5),sin(.31+mirror*2*pi*i/5)) for i in g}
                D=seed_delta(P,turn); p,x,y=decode(P,turn,D)
                s=abs(P[a]-P[h]); Q=[P[i] for i in g]+[p,x,y]
                gaps={(i,j):abs(abs(Q[i]-Q[j])/s-1) for i,j in combinations(range(len(Q)),2)}
                hits={ij for ij,gap in gaps.items() if gap<1e-10}
                # Compare only after decoding. Writer role order: pole, square closer, remaining slot.
                G,stats=write_step(g,(a,h),None,4,len(Q)); assert not stats[-1]
                assert hits=={(i,j) for i in G for j in G[i] if i<j}
                assert all(abs(z-t)>1e-8*s for z,t in combinations(Q,2))
                worst=min(worst,min(gap for ij,gap in gaps.items() if ij not in hits));count+=1
    print(f'{count} marked/reflected charts; all 28 pair signs match; smallest relative nonedge gap {worst:.6f}')

if __name__=='__main__':audit()
