"""Witnesses against unconditional signed identification of distinct named pair factors."""
from itertools import combinations, permutations
from r37_pair_subset_projectors import V,pairs,P

def main():
    probes=list(combinations(range(28),2));w={}
    # Cycle C8 remains legal after every relabeling. Pin the first site and orientation.
    for rest in permutations(range(1,8)):
        if rest[0]>rest[-1]:continue
        cyc=(0,)+rest;m=sum(1<<P[tuple(sorted((cyc[i-1],cyc[i])))] for i in range(8))
        for i,j in probes:w.setdefault((i,j,m>>i&1,m>>j&1),m)
        if len(w)==4*len(probes):break
    assert len(w)==1512
    A=set(range(4));cross=[i for i,(u,v) in enumerate(pairs) if (u in A)!=(v in A)];M=sum(1<<P[(i,i+4)] for i in A);free=[i for i in cross if not M>>i&1];assert len(free)==12
    forbidden=[(sum(1<<P[e] for e in combinations(t,2)),k) for k in (3,7) for t in combinations(V,k)]
    def legal(m):return all((m&q!=q if k==3 else bool(m&q)) for q,k in forbidden)
    assert all(legal(m) for m in set(w.values()))
    family={M|sum(1<<e for t,e in enumerate(free) if i>>t&1) for i in range(1<<12)};assert len(family)==4096 and all(map(legal,family))
    print('distinct-pair probes',len(probes),'realized two-value patterns',len(w),'independent binary choices',len(free),'legal named assignments',len(family))
if __name__=='__main__':main()
