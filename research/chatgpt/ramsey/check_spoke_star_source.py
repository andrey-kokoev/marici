"""Test each closed first neighborhood of the 13, before consulting a host.
For each legal star on the prefix, count choices for a second row that meets
both the star vertex and 14. Do not prescribe its other links."""
from itertools import combinations
from check_six_spoke_row_origins import g,V,h,legal
pfx=set(range(16));extras={13,14,15};role=21
# First test with a single prescribed link, 14 first; keep 13 and 15 open.
for u in sorted(V):
    for s in (set(),{13},{15},{13,15}):
        r=g[u]|{u,14}|s
        if all(not all((j in h[i])==b for i,j in combinations(q,2)) for k,b,w in ((3,True,r),(4,False,pfx-r)) for q in combinations(w,k)):
            print('star meets 14: center',u,'extra first',sorted(r&extras))
for known in [{14},extras]:
    print('fixed star links to',sorted(known),'as in the 22')
    old=V|known;cs=[]
    for k,b in ((3,True),(4,False)):
        for q in combinations(sorted(old),k):
            if all((j in h[i])==b for i,j in combinations(q,2)):cs.append((set(q),b))
    def valid(r):return all((q-r if b else q&r) for q,b in cs)
    for source in sorted(V):
        r0=g[source]|{source};r=r0|(h[role]&known)
        if not valid(r):continue
        # Candidate next row meets the new star. Exclude first triangles
        # and second fours in its augmented 1-neighborhood/0-neighborhood.
        no=[set(q) for q in combinations(sorted(r),2) if q[1] in h[q[0]]]
        allowed=[]
        for oldrow in legal:
            for k in range(len(known)):
                for q in combinations(sorted(known-{14}),k):
                    t=oldrow|{14}|set(q)
                    if valid(t) and all(not s<=t for s in no):allowed.append(frozenset(oldrow))
        print('center',source,'possible next spoke rows',len(set(allowed)), 'singleton',sorted(allowed[0]) if len(set(allowed))==1 else '-')
