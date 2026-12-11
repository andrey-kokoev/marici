"""Lossy misses-only vs sound dominance for existence, allowing overlapping panels."""
from collections import Counter,defaultdict
from itertools import combinations
from ramsey35_member_profile import catalogue,inspect


def audit(n,edges):
    a=[0]*n
    for i,j in edges: a[i]|=1<<j; a[j]|=1<<i
    V=range(n); pairs={sum(1<<i for i in t) for t in combinations(V,2) if t not in edges}
    fours=[sum(1<<i for i in t) for t in combinations(V,4) if all(p not in edges for p in combinations(t,2))]
    labels=sorted([0]+[1<<i for i in V]+list(pairs)); info={}
    for p in labels:
        blocked=0
        for i in V:
            if p>>i&1:blocked|=a[i]
        info[p]=(sum(1<<j for j,t in enumerate(fours) if not p&t),blocked)
    def ok(p,q):return not(info[p][0]&info[q][0] or info[p][1]&q)
    def live(pp):return any(ok(p,q) for p in pp for q in pp)
    groups=defaultdict(list)
    for p in labels:groups[info[p][0]].append(p)
    reps=[min(g,key=lambda p:(p.bit_count(),p)) for g in groups.values()]
    def dominates(r,p):
        m,b=info[p];h,c=info[r];return not(h&~m or c&~b) and (info[r]!=info[p] or r<p)
    front=[p for p in labels if not any(dominates(r,p) for r in labels)]
    truth=bool(inspect(n,edges)[1]);assert live(front)==truth
    witness=None
    if truth and not live(reps):
        for p in labels:
            for q in labels:
                if ok(p,q):
                    r=min(groups[info[p][0]],key=lambda t:(t.bit_count(),t));s=min(groups[info[q][0]],key=lambda t:(t.bit_count(),t));witness=(p,q,r,s,edges);break
            if witness:break
    # Can an adversary pick one panel per misses class and lose ALL witnesses?
    def bad_choice(ds):
        if any(not g for g in ds):return None
        if not ds:return []
        g=min(ds,key=len);rest=[h for h in ds if h is not g]
        for p in g:
            rem=bad_choice([[q for q in h if not ok(p,q)] for h in rest])
            if rem is not None:return [p]+rem
        return None
    bad=bad_choice(list(groups.values())) if truth and 0 not in groups else None
    return len(labels),len(front),bool(witness),bad

if __name__=='__main__':
    c=Counter();first=True
    for n in range(1,14):
        for idx,e in enumerate(catalogue(n),1):
            p,f,fail,w=audit(n,e);c.update({'original':p,'front':f,'lossy_fail':fail,'parents':1,'reduced':f<p})
            if w is not None:
                c['adversarial_fail']+=1
                if first: print('first adversarial',n,idx,'masks',w,flush=True);first=False
    print(c)
