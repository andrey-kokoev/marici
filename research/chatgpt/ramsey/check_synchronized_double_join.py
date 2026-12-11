"""All cross-sheet rules invariant under simultaneous tour advance.
The two internal colorings remain the actual retained source. Only mixed
3+2 obstructions are needed: neither sheet has a monochromatic four-set.
"""
from itertools import combinations
from check_tip_bank_walk import sites, red


def itinerary():
    p,q=16,0
    seq=[]
    while p not in seq:
        seq.append(p)
        bank=[v for v in sites if red(q,v)]
        def fork(z):
            via={u for u in bank if u!=z and red(p,u) and
                 any(v!=p and red(u,v) and red(v,z) for v in bank)}
            return len(via)>1
        z,=(v for v in bank if red(p,v) and fork(v))
        p,q=q,z
    assert (p,q)==(16,0) and set(seq)==set(sites)
    return seq


def audit():
    seq=itinerary();n=len(seq);V=range(n)
    def source(i,j): return red(seq[i],seq[j])
    assert all(source(i,j)==source((i+1)%n,(j+1)%n) for i in V for j in V)
    bans=[]
    for k in (False,True):
        pair=[p for p in combinations(V,2) if source(*p)==k]
        tri=[t for t in combinations(V,3) if all(source(*p)==k for p in combinations(t,2))]
        # The seam is directed left -> right; no reflection is assumed.
        bans.append({sum(1<<d for d in {(j-i)%n for i in L for j in R})
                     for t in tri for p in pair for L,R in ((t,p),(p,t))})
    legal={m for m in range(1<<n) if not any(not (m&t) for t in bans[0])
           and not any(m&t==t for t in bans[1])}
    expected={sum(1<<d for d in V if (diag if d==shift else not source(shift,d)))
              for shift in V for diag in (False,True)}
    assert legal==expected
    print(n, 'alignments; two matching colors each;', len(legal), 'legal directed seams')


if __name__=='__main__': audit()
