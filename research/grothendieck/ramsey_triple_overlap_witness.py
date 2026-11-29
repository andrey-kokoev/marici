"""Reachable parity trade for (3,7): four opposite pairs of cube labels and
two isolated sites. Prefix terms select one parity demand; the common suffix
has the three bit-coordinate demands. No threshold or catalogue needed."""
from itertools import combinations
from ramsey_overlap_order import profile
from ramsey_overlap_suffix import extend,terms
V=range(10);E={(i,7^i) for i in range(4)};F=(1<<10)-1
ind=lambda t: E.isdisjoint(combinations(t,2))
assert not any(set(combinations(t,2))<=E for t in combinations(V,3)) and not any(ind(t) for t in combinations(V,7))
D={(sum(1<<i for i in t),False) for t in combinations(V,6) if ind(t)}
anchors=3<<8
S=[(anchors|sum(1<<i for i in range(8) if i>>j&1),False) for j in range(3)]
prefix=[(anchors|sum(1<<i for i in range(8) if i.bit_count()%2==par),False) for par in (0,1)]
assert D.issuperset(prefix+S) and not set(prefix)&set(S)
states=[extend(0,0,d) for d in prefix];assert profile(*states[0],S,10,2)==profile(*states[1],S,10,2)
for s in states:
    out=terms(*s,S,10);avoid=sum((-1)**i.bit_count()*z for i,z in enumerate(out));direct=sum(not m&s[1] and all(m&b for b,_ in S) for m in range(F+1));assert avoid==direct
    print('intersections',profile(*s,S,10,3)[-1],'all three',out[-1],'avoid all',avoid)
