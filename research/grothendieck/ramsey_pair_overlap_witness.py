"""Find a reachable single-demand-profile collision with two remaining demands.
Scan small legal parents and every same-color suffix pair. Prefix paths are
inclusion-exclusion selections, not legal attachments."""
from itertools import combinations
from ramsey_overlap_order import profile
from ramsey_overlap_suffix import extend,terms

def search(n):
 P=list(combinations(range(n),2));tris=list(combinations(range(n),3));fours=list(combinations(range(n),4))
 for graph in range(1<<len(P)):
    E={e for i,e in enumerate(P) if graph>>i&1}
    if any(set(combinations(t,2))<=E for t in tris) or any(set(combinations(t,2)).isdisjoint(E) for t in fours):continue
    D=[(sum(1<<i for i in e),True) for e in sorted(E)]+[(sum(1<<i for i in t),False) for t in tris if set(combinations(t,2)).isdisjoint(E)]
    for S in combinations(D,2):
        if S[0][1]!=S[1][1] or not S[0][0]&S[1][0]:continue
        states={(0,0):()}
        for d in D:
            if d not in S:states.update({r:path+(d,) for s,path in states.items() if (r:=extend(*s,d)) is not None and r not in states})
        seen={}
        for s,path in states.items():
            key=profile(*s,S,n,1);out=terms(*s,S,n)
            if key in seen and out!=seen[key][2]:return sorted(E),S,key,seen[key],(s,path,out)
            seen[key]=s,path,out
if __name__=='__main__':
 for n in range(3,7):
    ans=search(n);print(n,ans,flush=True)
    if ans:break
