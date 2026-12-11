"""Experimental common old-contact selector for [3,k] -> [3,k+1].
A pole misses the old graph and meets all new arms; arms mutually miss.
Compute arm count and old-to-arm links BEFORE calling the internal writer.
No requested order, stored footprint, alternate row, or endpoint graph.
"""
from dataclasses import dataclass
from itertools import combinations
from check_companion_side_growth import reduce_units
from ramsey_batch_links import wire_footprints


@dataclass
class ArmWrite:
    graph: list
    arms: int
    tight: set
    footprints: list
    open_before_orientation: int
    oriented_contact: tuple | None


def grow(g,k,edge,earlier):
    V=set(range(len(g))); tail,head=edge
    if head not in g[tail]:raise ValueError('expected an oriented old edge')
    # Every first neighborhood is second-linked in pairs; its final size
    # is <= k. A tight old vertex therefore has just one place for an arm.
    cap={v:k-len(g[v]) for v in V}
    tight={v for v in V if cap[v]==1}
    # With k arms every old vertex must hit an arm. Two sole contacts
    # cannot be the same arm: if their owners meet, that makes a triangle;
    # if they miss, the two owners and k-1 other arms are all second.
    m=k-1 if len(tight)>k else k
    # In the one-short case at most two old vertices can be unhit (they
    # form a first clique). At most two sole-contact owners per arm: three
    # would miss each other and the other k-2 arms. This is a rejection
    # bound, not a loop over smaller batches.
    if m==k-1 and len(tight)>2+2*m:
        raise ValueError('even a one-short pole exceeds the sole-contact capacity')
    A=range(m); known={}; cs=[]
    def require(edges,color): cs.append(([(e,color) for e in edges],None))
    if m==k:
        if len(tight)!=k:raise ValueError('full pole without a full set of tight owners')
        owners=sorted(tight)  # slot names only; move them with their owners
        for j,s in enumerate(owners):
            for t in A:known[s,t]=(t==j)
        # Every arm already has a sole-contact owner. No other old vertex
        # can have a sole contact: the same two-owner argument applies.
        lo={v:(1 if v in tight else 2) for v in V}
    else:
        # Two unhit vertices that miss each other make a second clique of
        # size k+1 with the arms. Leave the directed edge's head and its
        # unique neighbor outside the earlier stage unhit. Reserving this
        # particular first edge is a choice, NOT a forced contact.
        if not {tail,head}<=set(earlier):raise ValueError('missing inherited edge')
        other,=g[head]-set(earlier); omit={head,other}
        for v in omit:
            for t in A:known[v,t]=False
        # An unhit triple would be a first triangle. All others hit an arm.
        lo={v:int(v not in omit) for v in V}
        if tail not in tight:raise ValueError('no sole-contact slot name')
        known[tail,0]=True  # give its arm a name
    for v in V:
        for T in combinations(A,m-lo[v]+1):require([(v,t) for t in T],True)
        for T in combinations(A,cap[v]+1):require([(v,t) for t in T],False)
    for u,v in combinations(V,2):
        if v not in g[u]:continue
        for t in A:
            require([(u,t),(v,t)],False)  # cannot share an arm
            if lo[u]+lo[v]==m:require([(u,t),(v,t)],True)  # must cover all arms
    # An independent old set I can join all arms that miss all of I.
    # Each group of k+1-|I| arms must therefore hit I at least once.
    for size in range(1,min(k,len(V))+1):
        for I in combinations(V,size):
            if any(j in g[i] for i,j in combinations(I,2)):continue
            for T in combinations(A,k+1-size):require([(v,t) for v in I for t in T],True)
    z,_=reduce_units(cs,known)
    if z is None:raise ValueError('inconsistent capacity obligations')
    open_count=len(V)*m-len(z); oriented=None
    if open_count:
        # At the marked spoke select the neighboring owner in the inherited
        # stage. This fixes handedness. There is no alternative-write loop.
        if m!=k or tail not in tight or head in tight:raise ValueError('no orientation rule')
        next_owner,=g[tail]&tight&set(earlier)
        choice=(head,owners.index(next_owner)); assert choice not in z
        oriented=(head,next_owner)
        z,_=reduce_units(cs,{**z,choice:True})
    if z is None or len(z)!=len(V)*m:raise ValueError('footprints not determined')
    rows=[{v for v in V if z[v,t]} for t in A]
    out,trace=wire_footprints(g,[set(),*rows],(3,k+1))
    assert not trace.copies and not trace.defaults
    pole=len(g); assert out[pole]==set(range(pole+1,len(out)))
    assert all(out[v]-V=={pole} for v in out[pole])
    return ArmWrite(out,m,tight,rows,open_count,oriented)
