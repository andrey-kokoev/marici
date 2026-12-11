"""Test legality and exact three-vertex replay for both linked marks, in both directions."""
from itertools import combinations,product
from check_mate_batch_symmetry import A
from ramsey_batch_links import wire_footprints

for old in ({0,2,3,6,8},{0,1,2,3,6,8}):
    print('old first contacts',sorted(old))
    for x,y in product((False,True),repeat=2):
        r=old|({14} if x else set())|({16} if y else set());h=[s.copy() for s in A]+[r]
        for i in r:h[i].add(17)
        bad=next((q for k,c in [(4,True),(5,False)] for q in combinations(range(18),k) if all((j in h[i])==c for i,j in combinations(q,2))),None)
        results=[]
        for keep,other in [(14,16),(16,14)]:
            order=list(range(14))+[keep]+[i for i in range(14,18) if i!=keep];target=[{j for j,v in enumerate(order) if v in h[u]} for u in order];base=set(range(15));out,tr=wire_footprints([s&base for s in target[:15]],[s&base for s in target[15:]],(4,5));edge=order.index(other),order.index(17)
            results.append((edge[1] in out[edge[0]],'forced' if edge in tr.forced else 'copy' if edge in tr.copies else 'default',out==target))
        print((x,y),'forbidden clique',bad,'predicted mark / rule / exact',results)
