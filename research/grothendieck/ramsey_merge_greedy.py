"""Search equality partitions, using bitsets of exact single-omission witnesses.
Greedy upper bound only. Run with --verify to recheck with the permutation oracle.
"""
from itertools import combinations, permutations
from ramsey_two_shape_merge import V,shape,uncovered
import sys
P=list(combinations(V,2)); ix={p:i for i,p in enumerate(P)}

def tables(k):
 E=shape(k); words=set()
 for a in permutations(range(k)):
    for b in permutations(range(k,9)):
        p=a+b;words.add(sum(1<<i for i,(x,y) in enumerate(P) if E[p[x]][p[y]]))
 words=sorted(words);allbits=(1<<len(words))-1
 h=[sum(1<<j for j,w in enumerate(words) if w>>i&1) for i in range(36)]
 for t in combinations(V,k):
    order=t+tuple(x for x in V if x not in t);p=[order.index(x) for x in V];b=[h[ix[tuple(sorted((p[x],p[y])))]] for x,y in P];yield allbits,b

def search():
 cases=list(tables(3))+list(tables(4));alive=[a for a,_ in cases];rows={i:[i] for i in range(36)}
 from itertools import combinations as pairs
 masks={(i,j):[a^(b[i]^b[j]) for a,b in cases] for i,j in pairs(rows,2)}
 while True:
    best=None
    for i,j in pairs(rows,2):
        cut=[x&y for x,y in zip(alive,masks[i,j])];score=min(x.bit_count() for x in cut),sum(x.bit_count() for x in cut)
        if score[0] and (best is None or score>best[0]):best=score,i,j,cut
    if best is None:break
    score,i,j,alive=best;rows[i]+=rows.pop(j)
 gs=[[P[i] for i in group] for group in rows.values() if len(group)>1];print(len(rows),'groups;', 'minimum witnesses',min(x.bit_count() for x in alive));print(gs)
 if '--verify' in sys.argv:
    for k in (3,4):assert not uncovered(gs,k)
    print('independent check: all omissions pass')
if __name__=='__main__':search()
