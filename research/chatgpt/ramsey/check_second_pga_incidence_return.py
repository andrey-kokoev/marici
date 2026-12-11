"""Circle intersection and leaf-neighbour readouts of the same marked move.
Use coordinates as persistent point identities, not array positions."""
from itertools import combinations
from check_first_pga_pentagon_center import elem,sub,norm
from check_pga_two_step_readouts import initial_pair,two_arm_step,shared_square
from incidence_round_trip import check_round_trip


def audit():
    seed,_=two_arm_step(initial_pair());g,_,_=shared_square(seed,(0,1));cycle=[0,1]
    while len(cycle)<5:
        i,=seed[cycle[-1]]-{cycle[-2]};cycle.append(i)
    p={i:elem([0]*k+[1]) for k,i in enumerate(cycle)}; O=elem([]);p[5]=O
    mark=p[0],p[1];s2=norm(sub(*mark));R2=norm(mark[0]);src=frozenset(p.values())
    def first(a,b):return norm(sub(a,b))==s2 or (O in (a,b) and norm(a)!=R2 and norm(b)!=R2)
    def forward(state):
        V,(a,b)=state
        c,=[v for v in V-{a,b} if first(a,v)]
        d,=[v for v in V-{a,c} if first(c,v)]
        x=sub(a,sub(c,d));assert x not in V and norm(sub(a,x))==norm(sub(d,x))==s2
        assert norm(sub(a,c))==norm(sub(d,c))==s2 and c!=x
        return V|{x},(a,b)
    def reverse(state):
        V,m=state
        N={v:{w for w in V-{v} if first(v,w)} for v in V}
        leaf,=[v for v in V if len(N[v])==1];x,=N[leaf]
        return V-{x},m
    def observe(state,_):
        V,m=state
        return m,{(u,v,first(u,v)) for u in V for v in V-{u}}
    start=src,mark;out=forward(start);p[6],=out[0]-src
    assert all(first(p[i],p[j])==(j in g[i]) for i,j in combinations(range(7),2))
    assert check_round_trip(start,mark,forward,reverse,observe,
             in_original_scope=lambda r:r[0] in src and r[1] in src)==start
    print('6 -> 7 -> 6 -> 7 -> 6: all ordered signs, coordinates and mark agree')

if __name__=='__main__':audit()
