"""Candidate first contact row. Reads site order, colors, mark and growth axis only."""
from itertools import combinations


def marked_prefix(K,order,mark):
    tail,head=mark
    if head not in K[tail]:raise ValueError('mark is not in the fixed color')
    band=set();cycle=None
    for v in order:
        ns=K[v]&band
        if any(b in K[a] for a,b in combinations(ns,2)):break
        band.add(v)
        if cycle is None and {tail,head}<=band and all(len(K[w]&band)==2 for w in band):
            reached={tail};todo=[tail]
            while todo:
                fresh=(K[todo.pop()]&band)-reached;reached.update(fresh);todo.extend(fresh)
            if reached==band:cycle=set(band)
    if cycle is None:raise ValueError('no marked cycle in the triangle-free prefix')
    return cycle,band


def first_y_row(g, order, mark, grow_y=False):
    V=set(order)
    K={v:(V-{v}-set(g[v]) if grow_y else set(g[v])) for v in V}
    D={v:V-{v}-K[v] for v in V}
    cycle,band=marked_prefix(K,order,mark)
    contacts=set(band);rim=band-cycle
    for v in V-band:
        ns=D[v]&rim
        if len(ns)!=1:continue
        t,=ns
        if any(b in D[a] for a in (D[v]&cycle)-D[t] for b in (D[t]&cycle)-D[v]):contacts.add(v)
    return contacts if grow_y else V-contacts
