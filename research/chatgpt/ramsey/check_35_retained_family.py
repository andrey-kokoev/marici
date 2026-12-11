"""Carry the marked signed graph AND its metric constraints, not a chosen root.
The graph-valued forward is search free. The interval boxes exercise two
members of the previous pole-selection experiment, not the whole fiber.
"""
from dataclasses import dataclass
from itertools import combinations
from fractions import Fraction
from mpmath import iv
from check_35_pole_selection import frame,verify,bound
from check_forward_spatial_pole_gate import gate,forced_bridge
from check_local_square_double_return_36 import forward,backward


@dataclass
class MetricFamily:
    graph: dict
    mark: tuple
    tag: int
    # Free variables are positions in Euclidean 3-space. An edge demands
    # d^2=1; a nonedge demands d^2!=1; all pairs demand d^2>0.
    # Old position variables retain their identities on extension.
    stages: tuple

    def advance(self):
        h,t=forward(self.graph,self.mark,self.tag)
        assert backward(h,self.mark,t)==(self.graph,self.tag)
        batch=tuple((i,j,j in h[i]) for i,j in combinations(sorted(h),2)
                    if i not in self.graph or j not in self.graph)
        return MetricFamily(h,self.mark,t,self.stages+(batch,))


def audit():
    iv.dps=45;g,tag,m,rows=frame()
    # In the regular-seed application seed_eight supplies the old-coordinate
    # parametrization. The incidence constraints themselves apply more widely.
    eight=MetricFamily(g,m,tag,(tuple((i,j,j in g[i]) for i,j in combinations(sorted(g),2)),))
    thirteen=eight.advance(); seventeen=thirteen.advance()
    assert [len(s) for s in seventeen.stages]==[28,50,58]
    G=thirteen.graph;H=seventeen.graph
    # Each three-contact bridge row has exactly one occupied solution.
    fresh=set(H)-set(G); tri={x:H[x]&G.keys() for x in fresh if len(H[x]&G.keys())==3}
    assert len(tri)==2
    print('bridge rows and occupied witnesses:',[(x,sorted(r),sorted(set.intersection(*(G[v] for v in r)))) for x,r in sorted(tri.items())])
    for mask,lo,hi in [(0,'0.8153951719796','0.8153951719833'),(2,'0.7923056699619','0.7923056699656')]:
        lo,hi=map(Fraction,(lo,hi));f=lambda x,s:gate(x,s,rows,1,mask)
        assert verify(f,lo,hi,g,tag,m,rows) is not None
        assert all(G[9+i]&g.keys()==set(r) for i,r in enumerate(rows))
        T=iv.mpf([bound(lo).a,bound(hi).b]);_,P=f(T,iv.sqrt)
        d=forced_bridge(P,G,H);assert 0<d and d<100 and (d<1 or d>1)
        print('mask',mask,'required 1; forced squared separation',d)

if __name__=='__main__':audit()
