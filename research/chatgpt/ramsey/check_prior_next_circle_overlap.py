"""Compare prior ordered edge supports with both next circles, before order 7."""
from itertools import permutations
from ramsey_forward_constructor import initial_pair, two_arm_step
from check_first_pga_pentagon_center import elem, sub, norm


def audit():
    seed,_=two_arm_step(initial_pair()); cycle=[0,1]
    while len(cycle)<5:
        v,=seed[cycle[-1]]-{cycle[-2]};cycle.append(v)
    p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)}
    s2=norm(sub(p[0],p[1]));frames=0
    for a,b,c in permutations(cycle,3):
        if b not in seed[a] or c not in seed[b]:continue
        hits={}
        for mid in seed[a]:
            d,=seed[mid]-{a}
            hits[d]={v for v in (a,b,c) if norm(sub(p[mid],p[v]))==s2}
        assert hits[c]=={a,c}
        d,=set(hits)-{c};assert hits[d]=={a}
        assert [k for k,h in hits.items() if h=={a}]==[d]
        if (a,b,c)==(0,1,4):print('end -> prior points on candidate circle:',hits)
        frames+=1
    assert frames==10
    print('Unique non-reused path in all ten frames; no order-7 or order-8 rows used.')

if __name__=='__main__':audit()
