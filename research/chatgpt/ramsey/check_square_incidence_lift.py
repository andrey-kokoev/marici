"""Experimental common footprint selector at the marked square eight.
Select ONE incidence relation on the old vertices before reading the branch.
For the diagonal branch, lift that relation and its transposed complement.
No signed turn, modular source, requested order or sibling graph is an input.
"""
from dataclasses import dataclass
from itertools import combinations
from ramsey_batch_links import wire_footprints
from check_companion_side_growth import reduce_units


@dataclass
class Frame:
    corners: set
    spokes: set
    band: dict  # corner -> old spoke pair (one of the four possible edges)


def select_band(g,edge,earlier):
    V=set(range(len(g))); C={v for v in V if len(g[v])==3}; U=V-C
    assert len(C)==len(U)==4 and all(len(g[c]&C)==2 and len(g[c]&U)==1 for c in C)
    assert all(len(g[u]&U)==len(g[u]&C)==1 for u in U)
    mate={c:next(iter(g[c]&U)) for c in C}
    assert all((d not in g[c])==(mate[d] in g[mate[c]]) for c,d in combinations(C,2))
    # Rows are distinct edges of the spoke cycle, i.e. pairs from different
    # old matching edges. A corner cannot take its own spoke.
    pairs={frozenset(e) for e in combinations(U,2) if e[1] not in g[e[0]]}
    options={c:{e for e in pairs if mate[c] not in e} for c in C}
    tail,head=edge; assert mate[tail]==head
    forward,=g[tail]&C&set(earlier)
    options[forward]={e for e in options[forward] if head in e}
    band={}
    while options:
        singles={c:next(iter(opts)) for c,opts in options.items() if len(opts)==1}
        if not singles or len(set(singles.values()))!=len(singles):raise ValueError('unresolved incidence cycle')
        band.update(singles)
        options={c:opts-set(singles.values()) for c,opts in options.items() if c not in singles}
    return Frame(C,U,band)


def footprints(frame,target):
    C,U,B=frame.corners,frame.spokes,frame.band
    # Indices serialize roles. Neither the contact choice nor its class is
    # determined by comparing numerical labels.
    if target==(3,5):
        return [set()]+[{c}|B[c] for c in sorted(C)]
    if target==(4,4):
        first=[(C-{c})|B[c] for c in sorted(C)]
        second=[(U-{u})|{c for c in C if u not in B[c]} for u in sorted(U)]
        return [U,*first,*second]
    raise ValueError('unimplemented target')


def lift(g,frame,target):
    return wire_footprints(g,footprints(frame,target),target)


def triangle_pole_audit(g,frame):
    """Conditional order-13 lemma. No star or arm--spoke link is assumed.
    All old degrees gain up to four, and two missed vertices have <=2
    common first contacts (see proof note). Thus each old corner meets
    its own distinct new vertex, leaving one vertex missing every corner.
    """
    n=len(g); C=frame.corners; U=frame.spokes
    f={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
    arms={c:n+i for i,c in enumerate(sorted(C))}; pole=n+len(arms); V=range(pole+1)
    f.update({(c,j):j==arms[c] for c in C for j in V[n:]})
    cs=[]
    for size,color in ((3,True),(5,False)):
        for q in combinations(V,size):
            es=list(combinations(q,2))
            if all(f.get(e,color)==color for e in es):
                cs.append(([(e,not color) for e in es if e not in f],q))
    # Universal implication on the OLD spoke cycle: a meet at u would
    # demand a meet at either adjacent spoke v. Both adjacent spokes meet
    # one another, so the two required meets would make a first triangle.
    for u in U:
        adjacent=U-{u}-g[u]; a,b=adjacent; assert b in g[a]
        for v in adjacent:
            z,proof=reduce_units(cs,{(u,pole):True,(v,pole):False})
            assert z is None and proof[-1][0]=='conflict'


def outside_moments(g,frame):
    """Conditional exclusion audit only; never called by select_band or lift.
    In a [4,4] graph of order 17 all first degrees are 8. Distinct vertices
    have 3 common first contacts on a first edge, 4 otherwise. See
    check_eight_gram_obstruction.py for the elementary counting proof.
    Subtract the contributions of old vertices from each ordered pair count.
    """
    C,U=frame.corners,frame.spokes
    total=lambda S:sum(8-len(g[v]) for v in S)
    def moment(S,T):
        return sum((8 if i==j else 3 if j in g[i] else 4)-len(g[i]&g[j]) for i in S for j in T)
    return total(C),total(U),moment(C,C),moment(C,U),moment(U,U)
