"""Classify legal extremizers with a fixed root, without input from a catalogue."""
from itertools import combinations as choose, permutations
from collections import Counter
V=range(8);P=list(choose(V,2));T=list(choose(V,3));Q=list(choose(V,4));U=255
def classify_side():
 a=[set() for _ in V];answers=set();hist=Counter()
 def go(i):
    if i==8:
        if any(all(v in a[u] for u,v in choose(t,2)) for t in T):return
        hist['triangle-free']+=1
        if any(all(v not in a[u] for u,v in choose(t,2)) for t in Q):return
        answers.add(frozenset((i,j) for i,j in P if j in a[i]));return
    for S in choose(range(i+1,8),3-len(a[i])):
        if any(len(a[j])==3 for j in S):continue
        for j in S:a[i].add(j);a[j].add(i)
        go(i+1)
        for j in S:a[i].remove(j);a[j].remove(i)
 go(0);return answers,hist

def image(edges,p):return frozenset(tuple(sorted((p[i],p[j]))) for i,j in edges)
def permask(mask,p):return sum(1<<p[i] for i in V if mask>>i&1)
if __name__=='__main__':
 legal,h=classify_side();rep=next(iter(legal));orbit={image(rep,p) for p in permutations(V)};assert legal==orbit
 # Identify the derived representative only after classification.
 E=frozenset((i,j) for i,j in P if (j-i) in (1,4,7));assert E in legal
 aut=[p for p in permutations(V) if image(E,p)==E];adj=[sum(1<<j for j in V if tuple(sorted((i,j))) in E) for i in V];print(h,'legal labelled sides',len(legal),'automorphisms',len(aut))
 # Both sides now use E in their own label. Rows are the A-neighbors across the split.
 rows=[r for r in range(256) if r.bit_count()==4 and not any(all(r>>k&1 for k in t) and not any(e in E for e in choose(t,2)) for t in T)]
 sol=set();prefix=Counter()
 def extend(R):
    i=len(R);prefix[i]+=1
    if i==8:
        g=[sum(1<<(k+1) for k in V)]+[1|(adj[k]<<1)|(R[k]<<9) for k in V]+[((U^adj[k]^(1<<k))<<9)|sum(1<<(j+1) for j in V if R[j]>>k&1) for k in V];assert all(x.bit_count()==8 for x in g)
        for q in choose(range(17),4):
            s=sum(g[u]>>v&1 for u,v in choose(q,2))
            if s in (0,6):return
        sol.add(tuple(R));return
    for r in rows:
        if any((r&s).bit_count()!=(2 if (j,i) in E else 3-(adj[i]&adj[j]).bit_count()) for j,s in enumerate(R)):continue
        if any((sum(s>>k&1 for s in R)+(r>>k&1)) not in range(max(0,4-(7-i)),5) for k in V):continue
        extend(R+[r])
 extend([]);print('prefix counts',sorted(prefix.items()),'legal cross tables',len(sol));R=min(sol);orbit={tuple(permask(R[p[i]],q) for i in V) for p in aut for q in aut};assert sol==orbit;print('representative rows',R,'rooted orbits',1)
