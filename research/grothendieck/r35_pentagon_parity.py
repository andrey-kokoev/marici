"""Small certificate for single-window packing, and irredundancy test."""
from itertools import combinations
P={0,1,2,3,8}; windows=[{(i+t)%13 for t in P} for i in range(13)]
D={0,3,4,5,6,7,10};counts=[sum(j in windows[d] for d in D) for j in range(13)];assert [j for j,n in enumerate(counts) if n%2]==[0];print('coordinate multiplicities',counts)
sets=list(combinations(range(13),5));viols=[sum(1<<i for i,W in enumerate(windows) if len(W.intersection(s))>=3) for s in sets];assert all(viols)
for k in range(1,14):
 good=[t for t in combinations(range(13),k) if all(sum(1<<i for i in t)&v for v in viols)]
 if good:print('fewest translates',k,'number of subsets',len(good),'example',good[0]);break
print('five-set violating only translate 0',next((s for s,v in zip(sets,viols) if v==1),None))
