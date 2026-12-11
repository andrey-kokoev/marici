"""Induced detour feasibility, not a search-free diagonal writer."""
from itertools import combinations
from check_local_square_double_return_36 import forward, backward, certify


def audit():
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    m = (0,1)
    eight, tag = forward(seed,m,None)
    residues = {x*x%17 for x in range(1,17)}
    D = {i:{(i+r)%17 for r in residues} for i in range(17)}
    for q in combinations(D,4):
        assert {v in D[u] for u,v in combinations(q,2)} == {True,False}
    # Any ordered first-sign pair normalizes to (0,1) by an affine map.
    maps = [m]
    for i in range(2,len(eight)):
        maps = [p+(x,) for p in maps for x in D if x not in p and
                all((x in D[y]) == (j in eight[i]) for j,y in enumerate(p))]
    assert len(maps)==2
    for p in maps:
        # Recover from the marked pair and transported centre, not a saved cut.
        q, = (q for q in maps if q[tag]==p[tag])
        g = {i:{j for j,x in enumerate(q) if x in D[y]} for i,y in enumerate(q)}
        assert (g,q.index(p[tag]))==(eight,tag)
        partial = [len(D[x]&set(p[:5])) for x in set(D)-set(p)]
        assert sorted(partial)==[2,2,3,3,3,3,3,4,4]
        frames=[(g,tag)]
        for k in (5,6):
            h,t=forward(g,m,frames[-1][1]); certify(g,h,k); g=h; frames.append((g,t))
        for expected in reversed(frames[:-1]):
            g,t=backward(g,m,t); assert (g,t)==expected
        assert backward(g,m,t)==(seed,None)
    print('Both marked diagonal embeddings return and continue through 13 and 17. Seven outside points have three or four seed contacts in each.')

if __name__=='__main__':audit()
