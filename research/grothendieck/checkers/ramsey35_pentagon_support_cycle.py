"""Exact search for a C5 attachment to the fixed 35-core, via support compatibility.
Order the five new positions around the BLUE cycle. Consecutive supports must
jointly hit every independent eight. All five supports must be disjoint.
"""
from collections import Counter
from itertools import combinations

N = 35
FULL = (1 << N) - 1

def rot(s, i):
    return ((s << i) & FULL) | (s >> (N - i))

def run():
    inds = [0]
    for i in range(N):
        nb = sum(1 << ((i+d) % N) for d in (1,-1,7,-7,11,-11,16,-16))
        inds += [s | (1 << i) for s in inds if not s & nb]
    eights = [s for s in inds if s.bit_count() == 8]
    assert len(eights) == 3360 and max(s.bit_count() for s in inds) == 8
    # Only the elementary upper bound 7 is used: two neighbors on the red C5.
    pool = [s for s in inds if s.bit_count() <= 7]
    reps = {min(rot(s,i) for i in range(N)) for s in pool}
    adj = {}
    for s in sorted(reps):
        missed = [b for b in eights if not s & b]
        possibles = [t for t in pool if not t & s and t.bit_count()+s.bit_count()>=8]
        for b in missed:
            possibles = [t for t in possibles if t & b]
            if not possibles: break
        for i in range(N):
            u = rot(s,i)
            if u not in adj: adj[u] = tuple(rot(t,i) for t in possibles)
    print('supports',len(pool),'rotation reps',len(reps),'compatible unordered pairs',sum(map(len,adj.values()))//2,flush=True)
    # Anchor at a minimum-degree support in the cycle, up to rotation of H.
    # The two neighbors of that anchor are unordered. For each, select its
    # other neighbor; those two other neighbors must be compatible as well.
    assert all(s.bit_count() < 8 for s in pool)
    paths=Counter(); neigh={u:set(vs) for u,vs in adj.items() if vs}
    print('nonisolated supports',len(neigh),'max degree',max(map(len,adj.values())),flush=True)
    eligible_pairs = 0
    for a in sorted(reps,key=lambda u:len(adj[u])):
        da=len(adj[a]); cand=[u for u in adj[a] if len(adj[u])>=da]
        eligible_pairs += len(cand)*(len(cand)-1)//2
        for b,e in combinations(cand,2):
            if b&e: continue
            paths['wedges']+=1
            used=a|b|e
            cs=[c for c in adj[b] if not c&used and len(adj[c])>=da]
            ds={d for d in adj[e] if not d&used and len(adj[d])>=da}
            for c in cs:
                for d in neigh[c].intersection(ds):
                    if not c&d:
                        cyc=(a,b,c,d,e)
                        assert all(not x&y for x,y in combinations(cyc,2))
                        assert all(all((x|y)&z for z in eights) for x,y in zip(cyc,cyc[1:]+cyc[:1]))
                        print('FOUND',cyc,flush=True);return
    print('neighbor pairs at minimum-degree anchors',eligible_pairs,'disjoint pairs',paths['wedges'],flush=True)
    print('no compatible disjoint 5-cycle',flush=True)

if __name__=='__main__':run()
