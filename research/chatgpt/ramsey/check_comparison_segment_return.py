"""Try segment membership as a retained-witness constraint at 7 -> 8.
Coordinates relative to seed centre, with unit circumradius. Extension
pairs (a,b) represent a+b*s with s the positive seed side length."""
from check_recovered_comparison_next import (trial,elem,sub,mul,conj,norm,Z,ONE,
    initial_pair,two_arm_step,shared_square)
from check_order7_comparison_return import read_comparison
from incidence_round_trip import check_round_trip


def audit(outside=False):
    seed,_=two_arm_step(initial_pair());cycle=[0,1];ref,_,_=shared_square(seed,(0,1))
    while len(cycle)<5:
        j,=seed[cycle[-1]]-{cycle[-2]};cycle.append(j)
    p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)};p[5]=Z;p[6]=sub(p[0],sub(p[3],p[2]))
    coord=lambda z:(z,Z); V=frozenset(map(coord,p.values()));mark=(coord(p[0]),coord(p[1]))
    s2=norm(sub(*[q[0] for q in mark])); O=coord(Z)
    def length2(x,y):
        a,b=(sub(u,v) for u,v in zip(x,y));c=mul(a,conj(b))
        return sub(norm(a),sub(Z,mul(s2,norm(b)))),sub(c,sub(Z,conj(c)))
    def first(x,y):
        return length2(x,y)==coord(s2) or (O in (x,y) and all(length2(q,O)!=coord(ONE) for q in (x,y)))
    def graph(W):return {x:{y for y in W-{x} if first(x,y)} for x in W}
    def forward(state):
        W,m=state;g=graph(W);a,b=read_comparison(g,m);leaf,=[v for v in W if len(g[v])==1];latest,=g[leaf]
        old,=(g[a]&g[b])-{latest};u=old[0]
        # Along u the old radius is 1 and the latest is 1-s^2.
        assert old==coord(u) and latest==coord(sub(u,mul(s2,u)))
        # 1<s<2: a 72-degree chord exceeds the 60-degree chord and is not a diameter.
        x=(u,u if outside else sub(Z,u));assert length2(x,old)==coord(s2)
        return W|{x},m
    def reverse(state):
        W,m=state;g=graph(W)
        # Exclude the seed rim and centre. Among the remainder only the new
        # point has two first contacts; the previous addition has three.
        x,=[v for v in W-{O} if length2(v,O)!=coord(ONE) and len(g[v])==2]
        return W-{x},m
    def obs(state,_):
        W,m=state;return m,{(x,y,first(x,y)) for x in W for y in W-{x}}
    start=V,mark;out=forward(start);x,=out[0]-V
    assert {i for i,v in p.items() if first(x,coord(v))}==ref[7]&set(range(7))
    # Compare independent reads on the two sides. The order-eight reader
    # uses the fixed chart, not the prior state, labels or saved comparisons.
    before=graph(V);a,b=read_comparison(before,mark)
    leaf,=[v for v in V if len(before[v])==1];previous,=before[leaf]
    centre,=(before[a]&before[b])-{previous}
    def read_eight(state):
        W,m=state;g=graph(W)
        off={v for v in W-{O} if length2(v,O)!=coord(ONE)}
        new,=[v for v in off if len(g[v])==2];prev,=off-{new}
        axis_centre,=g[new]-{O};ends=g[prev]-{O}
        assert m[0] in ends
        other,=ends-{m[0]}
        return (m[0],other),(axis_centre,length2(axis_centre,new))
    assert read_eight(out)==((a,b),(centre,length2(*mark)))
    print('Independent order-seven and order-eight reads agree: ordered ends, circle centre, squared radius.')
    assert check_round_trip(start,mark,forward,reverse,obs,in_original_scope=lambda r:r[0] in V and r[1] in V)==start
    print('outside' if outside else 'inside', ': exact coordinates and all incidences agree on both round trips')
    return x

if __name__=='__main__':
    inside=audit();outside=audit(outside=True)
    assert inside!=outside
