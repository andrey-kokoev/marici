"""Interval contraction certificate for the three early-parameter equations.
Uses only the regular marked pentagon, signed writer roles, branch choices
and three scalar enclosures. No stored spatial coordinates for any new point.
"""
from itertools import combinations
from mpmath import iv
from check_three_spatial_gates import schedule,evaluate,sq
from check_local_square_double_return_36 import forward,backward


class Jet:
    def __init__(self,x,d=(0,0,0)):self.x=x;self.d=d
    @staticmethod
    def cast(q):return q if isinstance(q,Jet) else Jet(iv.mpf(q))
    def __add__(p,q):
        q=Jet.cast(q);return Jet(p.x+q.x,tuple(a+b for a,b in zip(p.d,q.d)))
    __radd__=__add__
    def __neg__(p):return Jet(-p.x,tuple(-a for a in p.d))
    def __sub__(p,q):return p+-Jet.cast(q)
    def __rsub__(p,q):return Jet.cast(q)+-p
    def __mul__(p,q):
        q=Jet.cast(q);return Jet(p.x*q.x,tuple(p.x*b+a*q.x for a,b in zip(p.d,q.d)))
    __rmul__=__mul__
    def __truediv__(p,q):
        q=Jet.cast(q);assert 0 not in q.x
        z=p.x/q.x;return Jet(z,tuple((a-z*b)/q.x for a,b in zip(p.d,q.d)))
    def __rtruediv__(p,q):return Jet.cast(q)/p


def sqrt(p):
    p=Jet.cast(p);assert p.x>0
    y=iv.sqrt(p.x);return Jet(y,tuple(a/(2*y) for a in p.d))


CENTRE=('0.966635624737247773544406861234433727','-0.026443810462948579368513037104186329','-0.328989237757948954568647512296866824')
PRE=(('-.0256506387','-19.1130320','-14.2313943'),('.00143333496','.0200522244','.0603253003'),('.0154118042','16.5569621','12.9214643'))
MASK=48 # negative normals on the four arms, positive on the two remaining points


def audit():
    iv.dps=60; centre=list(map(iv.mpf,CENTRE));rad=iv.mpf('1e-18');pre=[list(map(iv.mpf,row)) for row in PRE]
    plan=schedule(); H=plan[-1]; box=[Jet(x+iv.mpf([-1,1])*rad,tuple(int(i==j) for j in range(3))) for i,x in enumerate(centre)]
    g,P=evaluate((box[0],0,box[1],box[2]),MASK,sqrt,plan)
    f,_=evaluate((centre[0],0,centre[1],centre[2]),MASK,iv.sqrt,plan)
    # T(x)=x-A F(x). Strict contraction into the interior of a closed box.
    L=max(sum(abs(int(i==j)-sum(pre[i][k]*g[k].d[j] for k in range(3))) for j in range(3)).b for i in range(3))
    shift=max(abs(sum(r*y for r,y in zip(row,f))).b for row in pre)
    assert L<1 and shift+L*rad<rad
    # At the fixed point F=0 (A is invertible since ||I-AJ||<1).
    # Unit edges follow by the point constructions and those three equalities.
    # Verify strict separation and exclude every unintended unit contact.
    for i,j in combinations(H,2):
        d=sq(P[i],P[j]).x;assert d>iv.mpf('.0025')
        if j in H[i]:assert 1 in d
        else:assert abs(d-1)>iv.mpf('.0080')
    # Check that the signed chain for every marked seed is transported by the
    # seed's dihedral symmetry, and that reversing each cut keeps its points.
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            graph=seed;tag=None;frames=[(graph,tag)];m=(a,h)
            for _ in range(3):graph,tag=forward(graph,m,tag);frames.append((graph,tag))
            perm={i:((a+(h-a)*i)%5 if i<5 else i) for i in H}
            assert {perm[i]:{perm[j] for j in row} for i,row in H.items()}==graph
            for old in reversed(frames[:-1]):graph,tag=backward(graph,m,tag);assert (graph,tag)==old
    print('All three scalar gates vanish at one root. Contraction bound',L,'; centre shift',shift)
    print('40 unit links, 96 non-unit pairs; ten marks. No new-point coordinates supplied.')

if __name__=='__main__':audit()
