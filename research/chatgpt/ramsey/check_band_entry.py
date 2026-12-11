"""Experimental first [4,5] contact selector. Input stops at the eight
and the named roles' footprints. No links among roles are inputs.
"""

def select_contacts(eight, seed, first_footprints, growing_first):
    A=set(range(len(eight))); S=set(seed); T=A-S
    def growing(row,universe):
        return row if growing_first else universe-row
    D=[growing(row,A-{i}) for i,row in enumerate(eight)]
    old=S|{t for t in T if len(D[t]&S)>=2}
    witnesses={}
    for role,row in first_footprints.items():
        X=growing(row,A)
        if len(X&T)!=1:continue
        t,=X&T
        # Test the opposite edge of t--role directly on the pentagon.
        W={(t,b,a) for a in S&X-D[t] for b in S&D[t]-X if b in D[a]}
        if W:witnesses[role]=W
    return old,witnesses
