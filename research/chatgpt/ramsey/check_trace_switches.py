"""Exact forced contacts for two-anchor tests on one fixed legal 23.
Scan the traces on 0..14, not graphs on the eight later vertices.
The result describes a conditional obstruction, never a write policy.
"""
from itertools import combinations
from check_guard_row_pairs import masks,row_masks


OLD=range(15)
LATE=range(15,23)
ALL=set(range(23))


def traces(f):
    g=[{j for j in OLD if j!=i and f[tuple(sorted((i,j)))]} for i in OLD]
    edges=masks(g,2,True);miss_pairs=masks(g,2,False);miss_triples=masks(g,3,False)
    n={j:sum(1<<i for i in OLD if f[i,j]) for j in LATE}
    for r in row_masks(g):
        # b must be missed (a shared first edge); h must be hit (a shared
        # second triple). The test for two late misses needs an old pair.
        b={j for j in LATE if any((n[j]&r&q)==q for q in edges)}
        h={j for j in LATE if any(not (n[j]|r)&q for q in miss_triples)}
        if b&h:continue
        pairs=[(j,k) for j,k in combinations(LATE,2) if not f[j,k] and
               any(not (n[j]|n[k]|r)&q for q in miss_pairs)]
        if any(j in b and k in b for j,k in pairs):continue
        yield {i for i in OLD if r>>i&1},h,b,pairs


def forced(domains,pin=None):
    hits=ALL.copy();misses=ALL.copy();exists=False
    for r,h,b,pairs in domains:
        h=h.copy();b=b.copy()
        if pin:
            j,val=pin;assert j in LATE
            (h if val else b).add(j)
        for j,k in pairs:
            if j in b:h.add(k)
            if k in b:h.add(j)
        if h&b:continue
        # All unassigned vertices can be hit together, or any ONE can be
        # missed while hitting the rest. Hence these bounds are exact.
        exists=True;hits&=r|h;misses&=(set(OLD)-r)|b
    return (hits,misses) if exists else None


def switches(f):
    ds=list(traces(f));result={}
    for j in LATE:
        pos=forced(ds,(j,True));neg=forced(ds,(j,False))
        if pos is None or neg is None:continue
        def cliques(group,k,first):
            return [q for q in combinations(sorted(group),k) if j in q and
                    all(f[e]==first for e in combinations(q,2))]
        ts=cliques(pos[0],3,True);qs=cliques(neg[1],4,False)
        if ts and qs:result[j]=(ts,qs)
    return result
