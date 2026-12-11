"""Test whether rooted automorphism orbits equal the two mark classes. Four-corner seed."""
from itertools import combinations, permutations, product
from collections import Counter
from ramsey34_directed_readout_growth import T

seed={(1,-1):1,(1,1):-1,(-1,-1):-1,(-1,1):1}
def cell(a,b):return seed.get((a,b),T(a,b))
def key(a,b):return tuple(sorted((cell(a,b),cell(b,a))))

def test(H,k):
    n=len(H);E=list(combinations(range(n),2)); K=sorted({key(H[i],H[j]) for i,j in E}); edge={p:K.index(key(H[p[0]],H[p[1]])) for p in E}
    rules=[(bad,{edge[e] for e in combinations(q,2)}) for size,bad in ((3,1),(k,0)) for q in combinations(range(n),size)]
    models=[b for b in product((0,1),repeat=len(K)) if all(any(b[i]!=bad for i in idx) for bad,idx in rules)]; print('n',n,'models',len(models))
    for bits in models[:1]:
        M=[[None if i==j else bits[edge[tuple(sorted((i,j)))]] for j in range(n)] for i in range(n)]
        G=[p for p in permutations(range(n)) if all(M[i][j]==M[p[i]][p[j]] for i,j in E)]
        print('group order',len(G),'root orbits',sorted({tuple(sorted({H[p[v]] for p in G})) for v in range(n)}));summary=Counter()
        for v in range(n):
            fix=[p for p in G if p[v]==v];orb=sorted({tuple(sorted({H[p[w]] for p in fix})) for w in range(n) if v!=w});groups={b:[s for s in orb if M[v][H.index(s[0])]==b] for b in (0,1)};summary[(len(fix),len(groups[0]),len(groups[1]))]+=1
            if v==0:print('root',H[v],groups)
        print('counts by (stabilizer size, classes over 0, classes over 1)',summary)
if __name__=='__main__':
    test([1,-1,-2,2,3],3);test([1,-1,-2,2,3,-3,-4,4],4)
