"""Closure from induced information (reveal colors on addition); first labeled ambiguity separately."""
from r35_straight_walk import adj
from itertools import combinations
from collections import Counter
V=set(range(13));rules=[];patterns=Counter()
for v in V:
 for a,b in combinations(adj[v],2):
    A=V-{a,b,v}-adj[v]-adj[a]-adj[b]
    for x,y in combinations(A,2):
        if y not in adj[x]:continue
        z,=(adj[a]&adj[b])-{v};seed=frozenset([v,a,b,x,y]);rules.append((seed,z));patterns[len({x,y}&adj[z])]+=1

def close(S):
 S=frozenset(S);history=[len(S)]
 while True:
    U=S|{z for r,z in rules if r<=S}
    if U==S:return history
    S=U;history.append(len(S))
print('rules',len(rules),'corner contacts',patterns,'five-seed histories',Counter(tuple(close(s)) for s,z in rules));
for k in range(5,14):
 good=[s for s in combinations(sorted(V),k) if close(s)[-1]==13];
 if good:print('minimum generating size',k,'count',len(good),'example',good[0],close(good[0]));break
# Count all label-preserving embeddings of a fixed abstract seed; root image fixed
# by transitivity. Compare with four root-fixing rotations of the whole graph.
def embeddings(t,used):
 if len(t)==len(used):yield used;return
 j=len(used)
 for y in V-set(used):
    if all((t[j] in adj[t[i]])==(y in adj[u]) for i,u in enumerate(used)):
        yield from embeddings(t,used+(y,))
for seed in [(12,10,11,0,1),good[0]]:
 E=list(embeddings(seed,(seed[0],)));print('fixed-first embeddings',seed,len(E),'distinct image sets',len(set(map(frozenset,E))))
