"""Root acceptance for (4,k). Compare the two capacity tests with direct
checking of the 17-site Paley assignment and all single cross-pair edits."""
from itertools import combinations
V=range(17);Q={x*x%17 for x in range(1,17)};A=sorted(Q);B=sorted(set(V)-{0}-Q)
E={p for p in combinations(V,2) if (p[1]-p[0])%17 in Q}
def uniform(s,c,g):return all((p in g)==c for p in combinations(sorted(s),2))
def subs(s):return [t for n in range(len(s)+1) for t in combinations(s,n)]
IA=[t for t in subs(A) if uniform(t,False,E)];IB=[t for t in subs(B) if uniform(t,False,E)];TB=[t for t in combinations(B,3) if uniform(t,True,E)]
def checks(g):
 C={a:{b for b in B if tuple(sorted((a,b))) in g} for a in A}
 false_ok=all(len(s)+max(len(t) for t in IA if all(C[a].isdisjoint(s) for a in t))<4 for s in IB)
 true_ok=not any(set(t)<=C[a] for t in TB for a in A) and not any(any(p in E for p in combinations(sorted(C[a]&C[b]),2)) for a,b in combinations(A,2) if (a,b) in E)
 direct=tuple(not any(uniform(t,c,g) for t in combinations(V,4)) for c in (False,True));assert (false_ok,true_ok)==direct;return direct
if __name__=='__main__':
 from collections import Counter
 assert checks(E)==(True,True);print('single cross edits (false_ok,true_ok)',Counter(checks(E^{tuple(sorted((a,b)))}) for a in A for b in B))
