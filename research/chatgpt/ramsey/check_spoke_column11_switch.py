"""When X misses 12, can we choose the 11 family before choosing Y?
Read old triangle blockers from X and each standalone candidate Z. Compare
with full verdicts independently computed by the parent-language audit."""
from itertools import combinations as K
from collections import Counter
from check_spoke_partner_languages import X,L,g,F,V,I,resp,star,lang,trip,side
R=g[11]&F;X0=[x for x in X if 12 not in x];Z=[z for z in L if z&F in (R,R-{14},R-{21})];print('X0,Z',len(X0),len(Z));classes=Counter();witness={};bad=[];passed=[]
for x in X0:
    compatible=[z for z in Z if lang(x)&(1<<I[z])];joint=[z for z in compatible if resp[star][x]&(1<<I[z])];classes[bool(compatible),bool(joint)]+=1
    if not compatible:bad.append(x)
    if joint:passed.append(x)
print('pair/joint',classes)
for rule,G in [('meet11',[x for x in X0 if 11 in x]),('miss11,meet16,miss5,8',[x for x in X0 if 11 not in x and 16 in x and not {5,8}&x])]:
    print(rule,len(G))
    for b in (False,True):
        blocks=[{tuple(sorted(t)) for t in trip[b] if t<=side(x,b)&side(z,b)} for x in G for z in Z];print('color',b,'empty',sum(not B for B in blocks),'universal',set.intersection(*blocks));todo=[B for B in blocks if B];cover=[]
        while todo:
            e=Counter(t for B in todo for t in B).most_common(1)[0][0];todo=[B for B in todo if e not in B];cover.append(e)
        print('cover',cover)
for exact in (True,False):
    G=[x for x in passed if (5 in x)==exact];target=R if exact else R-{14};goodZ=[z for z in Z if z&F==target and all(resp[star][x]>>I[z]&1 for x in G)];print('common written Z for meet5',exact,len(goodZ),[sorted(z-F) for z in goodZ]);assert goodZ
assert set(passed)=={x for x in X0 if 11 not in x and (16 not in x or bool(x&{5,8}))}
for x in X0:
    if 11 not in x and 16 in x and not x&{5,8}:
        print('split by 14',[(on, all((({6,14,24} if on else {15,16,17})<=x&z) for z in Z if (14 in z)==on)) for on in (False,True)])
from itertools import product
from check_spoke_partner_languages import S,blocked,edges
for y in S[star]:
    codes=[]
    for x in passed:
        z=frozenset((R if 5 in x else (R-{14})|{16})|{11,17,19,24});valid=set()
        for a,b,c in product((False,True),repeat=3):
            if any(blocked[u,k]>>I[v]&1 for u,v,k in [(x,y,a),(x,z,b),(y,z,c)]):continue
            if a==b==c and any(e<=side(x,a)&side(y,a)&side(z,a) for e in edges[a]):continue
            valid.add((int(a),int(b),int(c)))
        codes.append(valid)
    if all(codes):print('uniform companion extras',sorted(y-F),'uniform mutual bits',set.intersection(*codes))
print('projected successful masks conditional on 12 missed')
for x in passed:
    print(tuple(int(i in x) for i in (5,8,11,16)),[(k,sum(bool(resp[star][x]>>I[z]&1) for z in Z if z&F==t)) for k,t in [('copy',R),('-14',R-{14}),('-21',R-{21})]])
