"""Recover oppositeness from visible squares only, assuming a locally square 4-valent completion."""
from r35_straight_walk import adj
from itertools import combinations
from collections import Counter
v=12;N=sorted(adj[v]);pairs=set(combinations(N,2));truth={e for e in pairs if adj[e[0]]&adj[e[1]]=={v}};st={};example=None
for m in range(3,14):
 C=Counter()
 for t in combinations(range(12),m-1):
    S=set(t)|{v};vis=sorted(adj[v]&S);E=set(combinations(vis,2));turn={e for e in E if (adj[e[0]]&adj[e[1]]&S)-{v}};slots=vis+list(range(-1,-1-(4-len(vis)),-1));models=[]
    for i in range(1,4):
        M={tuple(sorted((slots[0],slots[i]))),tuple(sorted(slots[k] for k in range(1,4) if k!=i))}
        if M.isdisjoint(turn):models.append(M)
    forced=E.intersection(*models);assert forced<=truth
    C['total']+=1;C['any']+=bool(forced);C['applicable']+=bool(E&truth);C['all']+=bool(E&truth) and forced==E&truth
    if forced and example is None:example=(m,t,vis,turn,forced)
 st[m]=C
print('earliest',example);print('size: all visible opposites certified / patches containing a visible opposite, any certified',[(m,C['all'],C['applicable'],C['any']) for m,C in st.items()])
