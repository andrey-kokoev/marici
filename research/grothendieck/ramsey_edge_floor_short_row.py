"""Uniform necessary inequality with no fitted weights: bound number of
size-three rows in a four-clique of the miss graph. Bit intersections test
common partners; no test of jointly missed triples or degree deficits."""
from collections import Counter
from ramsey_edge_floor_relax import problem,parents,levels

def small_bound(g,cover_pairs=False):
 I,R,A,b=problem(g);F=[s for s in I if s.bit_count()==4];H=[sum(1<<j for j,s in enumerate(F) if not s&r) for r in R]
 adj=[sum(1<<j for j,n in enumerate(H) if not m&n) for m in H];small=sum(1<<i for i,r in enumerate(R) if r.bit_count()==3);best=-1
 pairs=[s for s in I if s.bit_count()==2]
 def visit(rem,mask,u,union):
    nonlocal best
    if not rem:
        if not cover_pairs or all(union&s for s in pairs):best=max(best,u)
        return
    if not mask or u+(rem if mask&small else 0)<=best:return
    while mask:
        bit=mask&-mask;i=bit.bit_length()-1;visit(rem-1,mask&adj[i],u+int(bool(bit&small)),union|R[i]);mask^=bit
 visit(4,(1<<len(R))-1,0,0);return best
if __name__=='__main__':
 for i,g in enumerate(parents(12,levels())):
    e=sum(v.bit_count() for v in g)//2;u=small_bound(g);v=small_bound(g,True);assert v<e-19;print(i,'edges',e,'short rows needed',e-19,'max',u,'with pair cover',v)
