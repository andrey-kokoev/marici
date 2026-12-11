"""Compare old batch projections before the extra row is written."""
from check_spoke_partner_languages import X,Y,L,g,F,V,lang,I,blocked
from collections import Counter
from itertools import combinations as K
X0=[x for x in X if 12 not in x];word=lambda z:tuple(sorted(z&set(range(24,28))));u=v=0
for x in X0:u|=lang(x)
for y in Y:v|=lang(y)
def common(G,b):return set.intersection(*(set(z if b else V-z) for z in G))
def cert(G,H,b):return [t for t in K(sorted(common(G,b)&common(H,b)),3) if all((j in g[i])==b for i,j in K(t,2))][:4]
for k in sorted({word(z) for z in L}):
 G=[z for z in L if word(z)==k];print(k,'alone/X/Y/both',len(G),*[sum((w>>I[z])&1 for z in G) for w in (u,v,u&v)])
G=[z for z in L if 26 in z];print('26',cert(X0,G,True),cert(X0,G,False))
G=[z for z in L if {24,25}<=z and 26 not in z];print('split coordinates',[(i,i in G[0]) for i in V if all(bool(u>>I[z]&1)==(i in z) for z in G) or all(bool(u>>I[z]&1)==(i not in z) for z in G)])
for H,B in [(X0,[z for z in G if not u>>I[z]&1]),(Y,[z for z in G if not v>>I[z]&1])]:print('split blockers',cert(H,B,True),cert(H,B,False));print('fixed',sorted(common(B,True)),sorted(common(B,False)))
