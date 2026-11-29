"""Horizon-free certificate. No future attachments generated; no threshold used."""
from r37_future_equivalence import decode,SRC,induce,independent_sets
V=[x for x in range(22) if x not in (0,3)];g=induce(decode(SRC.read_text().splitlines()[0]),V);h=g.copy();assert V[:2]==[1,2] and not g[0]&2
h[0]|=2;h[1]|=1
show=lambda m:tuple(x for i,x in enumerate(V) if m>>i&1)
mask=lambda vs:sum(1<<V.index(v) for v in vs)
def dead(a):return sum(1<<i for i,s in enumerate(a) if s.bit_count()==6)
I,J=independent_sets(g),independent_sets(h)
for a,L in ((g,I),(h,J)):
 assert max(s.bit_count() for s in L)==6 and not any(a[i]>>j&1 and a[i]&a[j] for i in range(20) for j in range(i))
q=mask((5,7,9,13,16,17));assert q in I and not q&~(dead(g)|g[0]|g[1]);assert not g[0]&g[1]
D=dead(h);assert D&3==3;exceptions=[]
# Seek a substitute with no more exposed sites and the same cardinality.
for s in I:
 if s&3!=3:continue
 if any(t.bit_count()==s.bit_count() and not t&~D&~s for t in J):continue
 exceptions.append(s);assert s.bit_count()==6
 F=[t for t in J if t.bit_count()==6];B=D|s
 forced=mask((16,));q1=next(t for t in F if t&~B==forced)
 q2=next(t for t in F if not t&forced and not t&~(B|h[V.index(16)]));print('exception',show(s),'force 16 using',show(q1),'miss',show(q2))
assert len(exceptions)==4
print('checked',sum(s&3==3 for s in I),'old independent sets containing pair;',len(exceptions),'exceptional sixes')
