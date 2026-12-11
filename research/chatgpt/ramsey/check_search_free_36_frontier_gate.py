"""Test the existing square obligations at [3,6], without trial fills or a
supplied 17-state. Reuse the previously certified two writes as input.
Group endpoint pairs by a necessary equality of their fresh witnesses.
"""
from itertools import combinations
from check_certified_frontier_chain import ceiling
from check_frontier_local_writes import write_step
from check_marked_cycle_difference import cycles
from check_shared_turn_chain import pent_turn


def open_paths(g,root):
    todo=[root]; seen=set(); result=set()
    while todo:
        t=todo.pop()
        if t in seen:continue
        seen.add(t);u,v,w=t
        other=(g[u]&g[w])-{v}
        if not other:
            result.add(t);continue
        x,=other;s=(u,v,w,x)
        for c,d in zip(s,s[1:]+s[:1]):
            todo.extend((c,d,z) for z in g[d]-set(s))
    return result


def gate(g,m,tag,k):
    frames=[p for p in cycles(g,m) if tag not in p and not g[tag].intersection(p)]
    assert frames
    possibilities=[]
    for p in frames:
        root=pent_turn({v:g[v]&set(p) for v in p},m)
        paths=open_paths(g,root)
        possibilities.append((len(paths),frozenset(frozenset((u,w)) for u,_,w in paths)))
    count,pairs=possibilities[0];assert all(x==possibilities[0] for x in possibilities)
    # A first neighbourhood is second-complete, so its total size is <= k-1.
    assert all(k-1-len(ns)==1 for ns in g.values())
    adj={u:{v for v in g if frozenset((u,v)) in pairs} for u in g}
    forced=set(m[:1]);todo=list(forced)
    while todo:
        add=adj[todo.pop()]-forced;forced.update(add);todo.extend(add)
    # Adjacent required pairs share the one available exterior contact at
    # their common endpoint. A whole connected component needs one witness.
    assert forced==set(g) and any(v in g[u] for u,v in combinations(forced,2))
    return len(frames),count,len(pairs),len(forced)


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            m=(a,h);g=seed;tag=None
            for k in (4,5):
                G,stats=write_step(g,m,tag,k,ceiling(len(g),k));assert not stats[-1]
                if tag is None:tag=len(g)
                g=G
            assert gate(g,m,tag,6)==(2,52,26,13)
    print('Ten marks; both frames give 52 directed paths and the same 26 endpoint pairs. One fresh witness forced across all 13 seed points: forbidden triangle.')

if __name__=='__main__':audit()
