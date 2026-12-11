"""All serial orders of the six normalized rows. At each subset, detect
charts in that prefix only, then enforce doubled-position protection on the
next row. This tests the policy, not a claimed serial construction."""
from itertools import combinations,permutations
from collections import Counter
from check_six_spoke_row_origins import h
from check_nested_seed_copy import blue_pair_templates
T=tuple(range(16,22));out=[];depths=[]
for flip in (False,True):
    g=[r.copy() for r in h]
    if flip:g[2].add(21);g[21].add(2)
    allowed={}
    for k in range(6):
        for tail in combinations(T,k):
            W=[*range(16),*tail];prefix=[{j for j,w in enumerate(W) if w in g[v]} for v in W];cs=blue_pair_templates(prefix);ok=set()
            for v in set(T)-set(tail):
                r={i for i,w in enumerate(W) if w in g[v]}
                if all(r.intersection(e) or not (r&p and p-r) for e,(_,p) in cs.items()):ok.add(v)
            allowed[frozenset(tail)]=ok
    passes=set();depth=Counter();longest=[]
    per={}
    for order in permutations(T):
        k=next((k for k,v in enumerate(order) if v not in allowed[frozenset(order[:k])]),6);depth[k]+=1
        per[order]=k
        if k==6:passes.add(order)
        longest.append(order[:k])
    depths.append(per)
    m=max(depth);print('flip',flip,'first options',sorted(allowed[frozenset()]),'depth',sorted(depth.items()),'max-prefix examples',sorted(set(q for q in longest if len(q)==m))[:3]);out.append(passes)
print('different stopping depths',sum(depths[0][q]!=k for q,k in depths[1].items()))
print('full orders second only / both / first only',len(out[0]-out[1]),len(out[0]&out[1]),len(out[1]-out[0]))
