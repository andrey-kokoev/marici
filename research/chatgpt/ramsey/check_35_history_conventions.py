"""Test the direct and opposite conventions on all marked host embeddings."""
from collections import defaultdict,Counter
from check_terminal_rule_next_host import adj,induced,forward_stages
from check_square_incidence_lift import select_band,footprints


def audit():
    V=set(range(13));g=list(forward_stages(3,4,2))[-1]; groups=defaultdict(list)
    for p in induced(g,V):groups[p[:2]].append(p)
    counts=Counter()
    for (a,h),ps in groups.items():
        S=set(ps[0]);assert len(ps)==2 and S==set(ps[1]);new=V-S
        actual={frozenset(i for i in S if adj(i,x)) for x in new}
        pole,=[x for x in new if not any(adj(x,i) for i in S)]
        assert all(adj(i,j)==(pole in (i,j)) for i in new for j in new if i!=j)
        for direct in (True,False):
            decoded,=[p for p in ps if any(adj(x,p[3]) and adj(x,h) for x in new)==direct]
            rowmode,=[p for p in ps if (p==decoded)==direct]
            frame=select_band(g,(0,1),set(range(5)))
            predicted={frozenset(rowmode[i] for i in r) for r in footprints(frame,(3,5))}
            assert predicted==actual
            counts[direct]+=1
    print(counts)

if __name__=='__main__':audit()
