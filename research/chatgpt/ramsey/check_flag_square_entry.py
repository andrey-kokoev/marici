"""Experimental entry from a marked regular source, not a seed constructor.
D is the class whose forbidden size increases. The two nested sets are
transported source roles. No vertex order or endpoint is a selector.
"""
from itertools import combinations

from check_source_boundary_write import append_rows, source_step
from check_pivot_preparation import marks, prepare
from check_pivot_reservation_write import write_batch


def entry_row(g, seed, earlier, source_target, target=(4,5)):
    delta=tuple(y-x for x,y in zip(source_target,target))
    if len(source_target)!=2 or len(target)!=2 or delta not in ((1,0),(0,1)):
        raise ValueError('expected a unit increase in one class')
    red=delta==(1,0)
    V=set(range(len(g))); S=set(seed); A=set(earlier); T=A-S
    if not S<A<V: raise ValueError('expected nested proper stages')
    D=g if red else [V-{v}-r for v,r in enumerate(g)]

    # On a legal source, a forbidden D clique through the new vertex
    # would require a forbidden D clique already in the source. Thus the
    # only row obligations are to hit the following opposite-class cliques.
    size=target[int(red)]-1
    needs={q for q in combinations(range(len(g)),size)
           if all(j not in D[i] for i,j in combinations(q,2))}
    layers=[]
    for W in (S,T):
        here={q for q in needs if W.intersection(q)}
        units={v for q in here if len(hit:=W.intersection(q))==1 for v in hit}
        if any(units.isdisjoint(q) for q in here):
            raise ValueError('singleton contacts do not cover this stage')
        layers.append(units); needs-=here

    # A later vertex attaches in D to exactly one member t of the added
    # stage. Take it if v--t belongs to an induced D square v--t--b--a--v
    # whose opposite edge a--b lies in the seed. The two set differences
    # exclude the diagonals. Distinct witnesses still give just one contact.
    squares={}
    for v in V-A:
        attached=D[v]&T
        if len(attached)!=1: continue
        t,=attached
        left=(D[v]&S)-D[t]; right=(D[t]&S)-D[v]
        witnesses={(t,b,a) for a in left for b in right if b in D[a]}
        if witnesses: squares[v]=witnesses
    if any(squares.keys().isdisjoint(q) for q in needs):
        raise ValueError('square contacts leave an obligation uncovered')
    contacts=set.union(*layers,set(squares))
    return (contacts if red else V-contacts), (layers,needs,squares)


def extend_source(g,seed,earlier,source_target):
    # No prefix fixture or requested output order. A failed write ends the
    # run. Earlier checks establish the preparation gates on these inputs.
    row,_=entry_row(g,seed,earlier,source_target)
    h=source_step(append_rows(g,[row]),earlier=earlier)
    while list(marks(h)):
        _,row,_=prepare(h); h=append_rows(h,[row])
    return write_batch(h)
