"""Use directed first-sign cycles, with no face or planar coordinates supplied."""
from collections import Counter
from itertools import permutations,combinations
from ramsey_relational_extensions import next_states
from check_oriented_boundary_balance import boundary
from check_square_incidence_lift import select_band,lift
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square


def cycles(g,m):
    vertices=set(g) if isinstance(g,dict) else set(range(len(g)))
    for end in permutations(vertices-set(m),3):
        c=m+end
        if all((c[j] in g[c[i]])==(j-i in (1,4)) for i,j in combinations(range(5),2)):yield c


def difference(g,m,o):
    cs=list(cycles(g,m));old,=[c for c in cs if o not in c and not g[o].intersection(c)];other,=[c for c in cs if c!=old]
    d=boundary(old);d.subtract(boundary(other));return {k:v for k,v in d.items() if v}


def audit():
    seed,_=two_arm_step(initial_pair());stats=Counter()
    for a,r in enumerate(seed):
        for h in r:
            m=a,h;g,_,_=shared_square(seed,m);O,=[i for i in range(5,len(g)) if not g[i]&set(range(5))];C={i for i,v in enumerate(g) if len(v)==3};U=set(range(8))-C
            d=difference(g,m,O);mate={c:next(iter(g[c]&U)) for c in C};assert set(d)=={tuple(sorted((i,j))) for i in C for j in C&g[i]}
            for prior in cycles(g,m):
                f=select_band(g,m,set(prior));H,_=lift(g,f,(3,5));new=set(range(len(H)))-set(range(len(g)));arm={c:next(iter(H[c]&new)) for c in C}
                out=[a]
                for _ in range(3):
                    v=out[-1];out.append(next(t for t in g[v]&C if mate[t] in H[arm[v]]))
                z=boundary(out);assert z==d or all(z[e]==-v for e,v in d.items());stats[(not g[O].intersection(prior),z==d)]+=1
    print('prior avoids centre neighbours, new directed square equals cycle difference:',stats)

if __name__=='__main__':audit()
