"""Audit named old roles on the 19, then compare projected languages at
31. No graph file or outside host. Distinguish post-hoc equality on F from
a forward choice of which restrictions to impose."""
from collections import Counter
from itertools import combinations as K
from check_spoke_partner_languages import g,F,X,Y,L,I,resp,star,S,lang
from check_finish_seat_necessity import parent,select
from check_pivot_reservation_write import rare_marks
P=parent((3,5));c=select(P);p=c.p;i,j=c.copies;sealed=13;W=set(range(len(P)))-{sealed,p}-P[sealed]-P[p];third,=P[i]&P[j]&W;print('rare common misses',sorted(W),'copy pair',c.copies,'third',third);assert third==11 and j==17
r11=frozenset(g[third]&F);r17=frozenset(g[j]&F);anyD={x:0 for x in X}
for R in resp.values():
    for x,z in R.items():anyD[x]|=z
words={frozenset(r&F) for r in L if any(z>>I[r]&1 for z in anyD.values())};print('all reachable F templates',sorted([sorted(F-w) for w in words]));assert words=={r17,r11,r11-{14},r11-{21},r11-{22},r11-{21,22}};assert {14,21,22}<=P[c.p]|g[c.p] and {14,21,22}<=g[c.p]&g[c.q]
labels={}
for x,z in resp[star].items():
    opts={frozenset(r&F) for r in L if z>>I[r]&1};labels[x]=(r17 in opts, bool(opts-{r17}))
print('supports (17,11-family)',Counter(labels.values()));
for D in sorted({frozenset(F-x) for x in X},key=sorted):print('first omissions',sorted(D),Counter(labels[x] for x in X if F-x==D))
assert all(use17==(12 in x) for x,(use17,_) in labels.items())
remaining=[x for x in X if 12 not in x];vary=sorted(set.union(*map(set,remaining))-set.intersection(*map(set,remaining)))
for k in range(len(vary)+1):
    explain=[]
    for q in K(vary,k):
        pos={tuple(i in x for i in q) for x in remaining if labels[x][1]};neg={tuple(i in x for i in q) for x in remaining if not labels[x][1]}
        if pos.isdisjoint(neg):explain.append((q,pos))
    if explain:print('controls for 11 branch if 12 missed',explain[:4]);break
for name,target in [('17',r17),('11 exact',r11),('11 minus14',r11-{14}),('11 minus21',r11-{21})]:
    a=sum(1<<I[r] for r in L if r&F==target);print(name,'legal projected rows',a.bit_count(),'pairwise with some Y by mask',[sum(bool(a&lang(y)) for y in ys) for _,ys in sorted(S.items())],'31 first rows by mask',[sum(bool(a&z) for z in R.values()) for _,R in sorted(resp.items())])
