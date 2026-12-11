"""Why does the three-row reservation require the first row to meet 12?
Enumerate single rows on the 28 only. Factor compatibility into the three
pair tests and, when the mutual links have the same sign, one old-pair test.
Do not use order-31 verdicts to build the candidate lists."""
from itertools import combinations as K,product
from collections import Counter
from check_spoke_five_release_records import run,enum

g=run((3,5),False);F=set.intersection(*g[24:]);V=set(range(28));X=enum(g,F,6,[]);Y=enum(g,F,7,[25]);L=enum(g,set(),0,[]);Z=[z for z in L if (z&F)==(g[17]&F)];print('candidates',len(X),len(Y),len(Z));
def side(r,c):return r if c else V-r
tri={b:[set(t) for t in K(sorted(V),3) if all((j in g[i])==b for i,j in K(t,2))] for b in (False,True)}
def opts(x,y):return tuple(b for b in (False,True) if not any(t<=side(x,b)&side(y,b) for t in tri[b]))
xy={(x,y):opts(x,y) for x in X for y in Y};xz={(x,z):opts(x,z) for x in X for z in Z};yz={(y,z):opts(y,z) for y in Y for z in Z};stats=Counter();patterns=Counter();obs=[];participating=set();support=set()
uniform={p:None for p in ['XY','XZ','YZ']};guard=Counter();
for x,y,z in product(X,Y,Z):
    a,b,c=xy[x,y],xz[x,z],yz[y,z];center=12 in x
    if not center and 26 in z:guard[bool(a),bool(b),bool(c)]+=1
    if not (a and b and c):continue
    if not center:
        for name,r,t in [('XY',x,y),('XZ',x,z),('YZ',y,z)]:
            witnesses={tuple(sorted(q)) for q in tri[True] if q<=r&t};uniform[name]=witnesses if uniform[name] is None else uniform[name]&witnesses
    stats[center,'pairwise']+=1;ok=False
    for edges in product(a,b,c):
        if len(set(edges))>1:ok=True;break
        on=edges[0];W=sorted(side(x,on)&side(y,on)&side(z,on));block={e for e in K(W,2) if (e[1] in g[e[0]])==on}
        if not block:ok=True;break
        if not center:obs.append(block);patterns[edges]+=1;participating.add(x)
    if ok:stats[center,'joint']+=1;support.add(x)
print('stats',stats,'all failed mutual assignments center missed',patterns,'first rows with pairwise candidate',len(participating));assert support==set(x for x in X if 12 in x)
print('universal triangles forcing mutual second',uniform,'pair tests if center missed and Z meets 26',guard)
for on in (False,True):
    overlaps=[{tuple(sorted(t)) for t in tri[on] if t<=side(x,on)&side(z,on)} for x in X if 12 not in x for z in Z if 26 in z];print('X/Z blockers when 12 missed and 26 met',on,set.intersection(*overlaps))
if obs:
    print('common blocker',set.intersection(*obs),'top',Counter(e for B in obs for e in B).most_common(15));left=obs.copy();cover=[]
    while left:
        e,_=Counter(e for B in left for e in B).most_common(1)[0];left=[B for B in left if e not in B];cover.append(e)
    print('sufficient pair list',cover)
