"""Fixed learned rule. Reverse candidates use the retained marked eight,
not historical batch labels. Enumeration here audits uniqueness, not speed."""
from itertools import combinations,product
from check_cross_route_return import initial_pair,two_arm_step,run
from check_flag_square_entry import extend_source

KEYS={1,3,4,7,8,11,12,13,15,17,19,20,23,24,25,26,27,28,31,32,34,36,37}
def bit(g,cy,i,v):
    k=(33+(cy.index(v)-i)%5 if v in cy else 1+sum(1<<d for d in range(5) if v in g[cy[(i+d)%5]]))
    return k in KEYS

def upper(g,cy):
    h=[set(r) for r in g]+[set() for _ in cy];n=len(g)
    for i in range(5):
        for v in range(n):
            if bit(g,cy,i,v):h[v].add(n+i);h[n+i].add(v)
        h[n+i].update(n+(i+d)%5 for d in (-1,1))
    return h

def lower(g,cy,eight):
    _,m,_=extend_source(g,set(cy),eight,(3,5));n=1+max(j for i,j in m)
    return [{j for j in range(n) if j!=i and m[tuple(sorted((i,j)))]} for i in range(n)]

def audit():
    p,_=two_arm_step(initial_pair());cy=[0,1];eight=set(range(8))
    while len(cy)<5:cy.append(next(iter(p[cy[-1]]-{cy[-2]})))
    _,m,_=run(p,(0,1),(3,5));g=[{j for j in range(24) if i!=j and m[tuple(sorted((i,j)))]} for i in range(24)];h=upper(g,cy);V=set(range(len(h)))
    assert not any(len({j in h[i] for i,j in combinations(q,2)})==1 for q in combinations(V,5))
    pools=[[v for v in V-eight if all((u in h[v])==bit(h,cy,i,u) for u in eight)] for i in range(5)]
    cuts=[q for q in product(*pools) if len(set(q))==5 and all((q[j] in h[q[i]])==(j-i in (1,4)) for i,j in combinations(range(5),2)) and all((v in h[q[i]])==bit(h,cy,i,v) for i in range(5) for v in V-set(q))];print('upper cut pool widths',list(map(len,pools)),'full matches',len(cuts));q,=cuts
    old=sorted(V-set(q));G=[h[v]&set(old) for v in old];assert G==g
    # The five later vertices of the thirteen: one pole misses the eight,
    # four arms meet the directed corner/spoke triples. Recover via traces.
    from check_square_source_growth import shared_square
    _,C,U=shared_square(p,(0,1));rows=[{c,U[(i+2)%4],U[(i-1)%4]} for i,c in enumerate(C)]+[set()]
    opts=[[v for v in set(old)-eight if G[v]&eight==r] for r in rows];cores=[s for s in product(*opts) if all((b in G[a])==(j==4) for (i,a),(j,b) in combinations(enumerate(s),2))];print('lower core pool widths',list(map(len,opts)),'star matches',len(cores));s,=cores
    src=sorted(eight|set(s));g13=[G[v]&set(src) for v in src];rebuilt=lower(g13,cy,eight);assert rebuilt==G and upper(rebuilt,cy)==h
    print('29 -> 24 -> 13 -> 24 -> 29; exact labelled equality')
if __name__=='__main__':audit()
