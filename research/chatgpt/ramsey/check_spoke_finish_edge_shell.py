"""Reserve column 11 away from the common first neighbors of the named
finish edge. Leave the whole edge neighborhood free, including 15."""
from check_spoke_partner_languages import F,g,L,I,X,Y,resp,S,star,lang,trip,side,V
from itertools import combinations as K
from collections import Counter,defaultdict
edge=g[8]&g[12]&F;R=g[11]&F;Z=[z for z in L if (z^R)&(F-edge)==set()];X0=[x for x in X if 12 not in x];print('edge',sorted(edge),'base',sorted(R-edge),'old completions',len(Z));
for d in sorted({tuple(sorted(R-z)) for z in Z}):
    G=[z for z in Z if tuple(sorted(R-z))==d];w=sum(1<<I[z] for z in G);print('d',d,'legal alone',len(G),'pair X missing12',sum(bool(lang(x)&w) for x in X0),'some Y',sum(bool(lang(y)&w) for y in Y),'joint',sum(any(T.get(x,0)&w for T in resp.values()) for x in X0))
M=F-R;from_misses=[z for z in L if not z&M];assert set(from_misses)==set(Z)
forced={u:next((t for t in K(sorted(M-g[u]),3) if all(j not in g[i] for i,j in K(t,2))),None) for u in sorted(R)}
print('first contacts forced by old misses alone',forced);assert {u for u,t in forced.items() if not t}=={14,21,22}
assert all(j not in g[i] for i,j in K((0,2,14,21),2))
assert {frozenset(R-z) for z in Z}=={frozenset(d) for k in range(4) for d in K((14,21,22),k) if not {14,21}<=set(d)}
