"""Reflection-equivariant trial embeddings of RGRG00 into the 13-core.
The embeddings are hypotheses, not consequences of the symbolic row alone.
The saved 17-vertex coloring is not used. Count triangles and blue cliques.
"""
from itertools import combinations,product
from check_longest_segment_growth import independence
N=13; source='RGRG00'; pairs=[(j,(3-j)%6) for j in range(6) if j<(3-j)%6]
orbits=sorted({tuple(sorted(pow(5,t,N)*j%N for t in range(4))) for j in range(1,N)})

def check(seed):
    rows=[sum(1<<j for j in range(N) if (j-i)%N in (1,5,8,12)) for i in range(N)]+[0]*4
    for t in range(4):
        q=N+t;rows[q]|=1<<(N+(t+1)%4)|1<<(N+(t-1)%4)
        for x in seed:
            j=x*pow(5,t,N)%N;rows[j]|=1<<q;rows[q]|=1<<j
    triangles=sum((rows[i]&rows[j]).bit_count() for i,j in combinations(range(17),2) if rows[i]>>j&1)//3
    return triangles,independence(rows)((1<<17)-1)

def select(reps,symbol,end):
    seed=[]
    for (a,b),r in zip(pairs,reps):
        first=(source[a]==symbol if source[a]!='0' else end=='first');seed.append(r if first else -r%N)
    return tuple(sorted(seed))

if __name__=='__main__':
    print('pairs',pairs,'orbits',orbits)
    for mode,reps in [('least', [o[0] for o in orbits]),('second',[o[1] for o in orbits])]:
        for symbol,end in product('RG',['first','last']):
            seed=select(reps,symbol,end);print(mode,symbol,end,seed,check(seed))
    # Choose reflection pairs before assigning an orientation. Use only core links.
    def red(i,j):return (i-j)%N in (1,5,8,12)
    fours=[set(q) for q in combinations(range(N),4) if not any(red(i,j) for i,j in combinations(q,2))]
    print('old blue fours',len(fours))
    for p in product(*[o[:2] for o in orbits]):
        T=set(p)|{-i%N for i in p}
        if all(T&q for q in fours):
            print('cover',p,'legal orientations',[s for s in product(*[(i,-i%N) for i in p]) if not any(red(i,j) for i,j in combinations(s,2))])
    from collections import Counter
    print('all one-per-orbit seeds:',Counter(check(s) for s in product(*orbits)))
