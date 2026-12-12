"""Two return laws on the ten reached ordered marked graph states and their flag-writer images."""
from dataclasses import dataclass, replace
from itertools import combinations
from check_frontier_local_writes import write_step
from check_square_frontier_chain import inverse
from check_flag_square_entry import extend_source


@dataclass(frozen=True)
class State:
    sites: tuple
    mark: tuple
    tag: int
    yes: frozenset  # unordered pairs of site labels, normalized smaller first; others are N


def state(g,m,t):
    return State(tuple(range(len(g))),m,t,frozenset((i,j) for i,j in combinations(range(len(g)),2) if j in g[i]))


def push(s):
    assert s.sites==tuple(range(13))
    g={v:set() for v in s.sites}
    for u,v in s.yes:g[u].add(v);g[v].add(u)
    (eight,t),=inverse(g,s.mark,s.tag,5,8)
    (five,_),=inverse(eight,s.mark,t,4,5)
    _,matrix,_=extend_source([g[i] for i in s.sites],set(five),set(eight),(3,5))
    assert set(matrix)==set(combinations(range(24),2))
    return State(s.sites+tuple(range(13,24)),s.mark,s.tag,frozenset(z for z,v in matrix.items() if v))


def pull(t):
    assert len(t.sites)==24
    old=t.sites[:13];keep=set(old)
    return State(old,t.mark,t.tag,frozenset((u,v) for u,v in t.yes if u in keep and v in keep))


def run():
    seed={i:{(i+1)%5,(i-1)%5} for i in range(5)}; targets=set()
    for i in seed:
        for j in sorted(seed[i]):
            m=i,j;g=seed;tag=None
            for k,n in [(4,8),(5,13)]:
                g,stats=write_step(g,m,tag,k,n);assert stats[-1]==0
                if tag is None:tag=5
            s=state(g,m,tag);child=push(s)
            assert pull(child)==s
            targets.add(child)
    assert len(targets)==10
    for t in targets:
        assert push(pull(t))==t
        for k,b in [(4,True),(5,False)]:
            assert not any(all((z in t.yes)==b for z in combinations(q,2)) for q in combinations(t.sites,k))
        # Exchange two outside labels in the relation only. This preserves legality, not image membership.
        def swap(v):return {13:14,14:13}.get(v,v)
        u=replace(t,yes=frozenset(tuple(sorted((swap(a),swap(b)))) for a,b in t.yes))
        assert u!=t and pull(u)==pull(t) and push(pull(u))!=u
    print('10 source returns; 10 exact image replays; 10 legal non-image exchanges failed replay.')

if __name__=='__main__':run()
