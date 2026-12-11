"""Signed residual requirements: remove private representatives; solve binary cores.
A literal i means select label i (positive labels numbered from 1); -i means omit it.
Returns an actual right cut if decided feasible. A wide unmatched core is undecided.
"""
from collections import deque


def separate(raw):
    clauses = sorted({tuple(sorted(set(c))) for c in raw if not any(-x in c for x in c)},key=lambda c:(len(c),c))
    owners={}
    def augment(i,seen):
        for x in clauses[i]:
            v=abs(x)
            if v in seen:continue
            seen.add(v)
            if v not in owners or augment(owners[v],seen):
                owners[v]=i;return True
        return False
    for i in range(len(clauses)):augment(i,set())
    core=set(range(len(clauses)))-set(owners.values());todo=deque(sorted(core));labels=set()
    while todo:
        i=todo.popleft()
        for x in clauses[i]:
            v=abs(x)
            if v in labels:continue
            labels.add(v);j=owners[v]  # otherwise an augmenting path exists
            if j not in core:core.add(j);todo.append(j)
    outer={v:(v in clauses[i]) for v,i in owners.items() if i not in core}
    assert not labels.intersection(outer)
    return [clauses[i] for i in sorted(core)],outer


def binary_cut(clauses):
    """Solve unary/binary residuals by strongly connected components of implications."""
    g={s*x:[] for c in clauses for x in c for s in (-1,1)};rev={v:[] for v in g}
    for c in clauses:
        if not c:return None
        assert len(c)<=2
        x,y=c[0],c[-1]
        for v,w in ((-x,y),(-y,x)):g[v].append(w);rev[w].append(v)
    seen=set();order=[]
    def visit(v):
        seen.add(v)
        for w in g[v]:
            if w not in seen:visit(w)
        order.append(v)
    for v in g:
        if v not in seen:visit(v)
    comp={}
    for v in reversed(order):
        if v in comp:continue
        i=len(comp);comp[v]=i;todo=[v]
        while todo:
            for w in rev[todo.pop()]:
                if w not in comp:comp[w]=i;todo.append(w)
    if any(comp[v]==comp[-v] for v in comp):return None
    return {v:comp[v]>comp[-v] for v in comp if v>0}


def test(raw):
    core,outer=separate(raw)
    if any(len(c)>2 for c in core):return 'undecided',core
    inside=binary_cut(core)
    if inside is None:return 'impossible',core
    cut=outer|inside
    assert all(any(cut.get(abs(x),False)==(x>0) for x in c) for c in raw)
    return 'feasible',sorted(v for v in cut if cut[v])


def split_tests(edges):
    # Both allowances one: selected side independent, omitted side a clique.
    return [(-i,-j) if (i,j) in edges else (i,j) for j in range(2,5) for i in range(1,j)]

if __name__=='__main__':
    for edges,expected in [({(1,2),(2,3),(3,4)},'feasible'),({(1,2),(3,4)},'impossible')]:
        raw=split_tests(edges);st,res=test(raw);print(st,res);assert st==expected
        # A larger residual on a fresh representative must not obscure the binary obstruction.
        raw.append((1,2,3,5));assert test(raw)[0]==expected
    assert test([(1,2,3),(-2,-4,-5),(5,6,7)])[0]=='feasible'
