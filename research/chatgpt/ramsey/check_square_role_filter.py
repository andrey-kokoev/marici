"""Experimental uniform candidate generator on the marked square eight.
The growing class and the forbidden sizes are inputs, not the order of
an extension. A rejected candidate already fails on the old eight.
"""
from itertools import combinations


def square_roles(g,frame,source,target):
    C,U,B=frame.corners,frame.spokes,frame.band
    delta=tuple(y-x for x,y in zip(source,target))
    if delta not in ((0,1),(1,0)):raise ValueError('expected one growing class')
    first=delta==(1,0); V=C|U
    # On its own shore the copy links to itself in the unchanged class,
    # and to every other vertex in the growing class. Across the shores
    # orient c -> u on B and u -> c off B. Take outgoing arcs in first.
    candidates={('pole',):set(U) if first else set()}
    for shore,other in ((C,U),(U,C)):
        for v in sorted(shore):
            cross=B[v] if v in C else {c for c in other if v not in B[c]}
            candidates['copy',v]=(shore-{v} if first else {v})|cross
    keep={};reject={}
    for role,R in candidates.items():
        bad={q for W,k,color in [(R,target[0],True),(V-R,target[1],False)]
             for q in combinations(sorted(W),k-1)
             if all((j in g[i])==color for i,j in combinations(q,2))}
        if bad:reject[role]=bad
        else:keep[role]=R
    return keep,reject
