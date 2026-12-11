"""Test the old equal-square-count continuation rule on the actual spoke.
Only a unique non-return exit makes a step. There is no numerical tie-break.
Count simple four-cycles through an edge as in check_intrinsic_turn.py."""
from itertools import combinations
from collections import Counter
from check_spoke_reflection_return import runs,maps
for n in (13,14,16,17):
    V=set(range(n));g=[s&V for s in runs[0][:n]];E=[(i,j) for i in V for j in g[i]]
    w={(i,j):sum(b in g[a] for a in g[i]-{j} for b in g[j]-{i} if a!=b) for i,j in E}
    succ={(i,j):[(j,k) for k in g[j]-{i} if w[j,k]==w[i,j]] for i,j in E};cycles=set()
    for e in E:
        seen=[];p=e
        while p not in seen and len(succ[p])==1:seen.append(p);p=succ[p][0]
        if p in seen:cycles.add(frozenset(seen[seen.index(p):]))
    print('order',n,'automorphisms',len(maps(g,g,[])),'directed seed',w[0,1],'exits',succ[0,1],'cycles by length',Counter(map(len,cycles)))
