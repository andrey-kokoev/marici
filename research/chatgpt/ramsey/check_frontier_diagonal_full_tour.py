"""Ordered marked graph tour via the ten-edge frontier eight and square-incidence 17."""
from dataclasses import replace
from itertools import combinations
from check_frontier_flag_marked_return import State,state,write_step,inverse
from check_frontier_flag_unordered_cut import graph
from check_square_incidence_lift import select_band,lift
from check_flag_square_entry import extend_source
from diagonal_return import parent, unmarked_parent


def cut(s,n):
    sites=s.sites[:n];old=set(sites)
    return State(sites,s.mark,s.tag,frozenset(z for z in s.yes if old.issuperset(z)))


def down(s):
    mark=s.mark
    if mark is None:
        g,mark=unmarked_parent(graph(s));tag=None
    else:
        g,tag=parent(graph(s),mark,s.tag)
    # Preserve serialization only after membership is known.
    return State(tuple(v for v in s.sites if v in g),mark,tag,
                 frozenset((i,j) for i,j in s.yes if i in g and j in g))


def pentagon(eight):
    (g,tag),=inverse(graph(eight),eight.mark,eight.tag,4,5)
    assert set(g)==set(range(5)) and tag is None
    return state(g,eight.mark,tag)


def up(s,first_contact=None):
    if len(s.sites)==5:
        row=None if first_contact is None else first_contact(graph(s),s.sites,s.mark)
        g,stats=write_step(graph(s),s.mark,s.tag,4,8,first_y=row);assert stats[-1]==0
        return state(g,s.mark,len(s.sites))
    eight=s if len(s.sites)==8 else down(s)
    five=down(eight);g=list(graph(s).values())
    if len(s.sites)==8:
        h,_=lift(g,select_band(g,s.mark,set(five.sites)),(4,4))
        return state(dict(enumerate(h)),s.mark,s.tag)
    assert len(s.sites)==17
    row=None if first_contact is None else first_contact(graph(s),s.sites,s.mark)
    _,matrix,_=extend_source(g,set(five.sites),set(eight.sites),(4,4),first_y=row)
    assert set(matrix)==set(combinations(range(24),2))
    return State(tuple(range(24)),s.mark,s.tag,frozenset(z for z,b in matrix.items() if b))


def run(first_contact=None):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for i in seed:
        for j in sorted(seed[i]):
            s=state(seed,(i,j),None);seen={}
            def visit(s):
                n=len(s.sites);assert seen.setdefault(n,s)==s
                k,l={5:(3,3),8:(3,4),17:(4,4),24:(4,5)}[n]
                for size,b in [(k,True),(l,False)]:
                    assert not any(all((z in s.yes)==b for z in combinations(q,2)) for q in combinations(s.sites,size))
            visit(s)
            for _ in range(2):
                for _ in range(3):
                    old=s;s=up(s,first_contact)
                    if len(s.sites) >= 17:
                        s=replace(s,tag=None)
                    assert cut(s,len(old.sites)).yes==old.yes;visit(s)
                s=replace(s,mark=None)
                for _ in range(3):s=down(s);visit(s)
    print('Ten directed marks; two full diagonal tours each; no tag at 17 or 24, no mark on descent from 24; exact structural returns and clique bounds passed.')

if __name__=='__main__':run()
