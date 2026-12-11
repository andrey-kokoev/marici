"""Select boundary orientation by agreement on old directed edges, not a supplied arm row."""
from itertools import combinations,product
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band


def audit():
    seed,_=two_arm_step(initial_pair());pent=set(range(len(seed)));count=0
    for a,ns in enumerate(seed):
        for h in ns:
            g,_,_=shared_square(seed,(a,h));V=set(range(len(g)));C={v for v in V if len(g[v])==3};U=V-C;cs=tuple(C)
            mate={c:next(iter(g[c]&U)) for c in C};pairs={frozenset(p) for p in combinations(U,2) if p[1] not in g[p[0]]}
            opt=[{p for p in pairs if mate[c] not in p} for c in cs]
            path=[a,h]
            while len(path)<len(pent):
                v,=seed[path[-1]]-{path[-2]};path.append(v)
            inherited={(u,v) for u,v in zip(path,path[1:]+path[:1]) if u in C and v in C};assert len(inherited)==2
            bands=[]
            for rows in product(*opt):
                if len(set(rows))!=len(cs):continue
                B=dict(zip(cs,rows));arcs={(c,d) for c in C for d in g[c]&C if mate[d] in B[c]};bands.append((B,arcs))
            for edge in inherited:
                win,=[B for B,arcs in bands if edge in arcs];assert win==select_band(g,(a,h),pent).band
            assert sorted(len(arcs&inherited) for _,arcs in bands)==[0,2];count+=1
    print(count,'marks: either inherited directed edge selects the same unique band, independently of reference rows')

if __name__=='__main__':audit()
