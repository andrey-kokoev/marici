"""Try a regular polygon with two chord lengths, not one length per first link.
Use exact rotor exponents mod n. No reference order-13 edge list or chart.
The independent upper writer is called only after the rotor decode.
"""
from itertools import combinations
from check_certified_frontier_chain import boundary
from check_frontier_local_writes import frontier, write_step


def marked_embeddings(g, m, near, n):
    # Pin the directed mark to the positive unit step in this chart.
    def extend(f):
        if len(f) == len(g):
            yield f
            return
        # Variable order affects run time only. Visit every possible position.
        v = max(g.keys()-f.keys(), key=lambda i: len(g[i] & f.keys()))
        for t in set(range(n))-set(f.values()):
            if all(near(t, s) == (u in g[v]) for u, s in f.items()):
                yield from extend({**f, v:t})
    yield from extend({m[0]:0, m[1]:1})


def decode(g, m, tag, n, k):
    paths = sorted(frontier(g, m, tag))
    circle = set(range(n))
    for d in range(2, (n+1)//2):
        steps = {1, n-1, d, n-d}
        near = lambda u,v: (v-u)%n in steps
        if any(all(near(i,j) for i,j in combinations(q,2)) for q in combinations(circle,3)): continue
        if any(not any(near(i,j) for i,j in combinations(q,2)) for q in combinations(circle,k)): continue
        for f in marked_embeddings(g, m, near, n):
            outside = circle-set(f.values())
            poles = [p for p in outside if not any(near(p,i) for i in f.values())]
            if len(poles) != 1: continue
            frame = poles[:]
            for u,_,w in paths:
                xs = [x for x in outside if near(f[u],x) and near(f[w],x)]
                if len(xs) != 1: break
                frame.extend(xs)
            if len(frame) != len(paths)+1 or set(frame) != outside or len(frame) != len(outside): continue
            # Use the same names for the same roles only for comparison.
            pos = {**f, **{len(g)+i:t for i,t in enumerate(frame)}}
            G = {i:{j for j in pos if near(t,pos[j])} for i,t in pos.items()}
            yield d,pos,G


def audit():
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    n0,zero,two = boundary(seed,4); assert not zero and not two
    summary = set()
    for a in seed:
        for h in seed[a]:
            m = a,h
            g,stats = write_step(seed,m,None,4,n0); assert not stats[-1]
            tag = len(seed)
            n,zero,two = boundary(g,5); assert not zero and not two
            solutions = list(decode(g,m,tag,n,5)); assert solutions
            ref,stats = write_step(g,m,tag,5,n); assert not stats[-1]
            assert all(G == ref for _,_,G in solutions)
            summary.add((tuple(sorted({d for d,_,_ in solutions})),len(solutions)))
            if m == (0,1): print('example: exponents by vertex role', sorted(solutions[0][1].items()))
    print('all ten directed marks: (second steps, chart counts)',summary)

if __name__ == '__main__': audit()
