"""External motif-range audit. Reuse the same clauses across alternative row-18 assumptions."""
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver
from check_guard_row_pairs import row_masks,trial


def run():
    G,_=trial(17);g=[r&set(range(18)) for r in G[:18]];ref=sum(1<<i for i in G[18] if i<18)
    rs=[r for r in row_masks(g) if r>>17 and (r^ref).bit_count()==4];known_good=ref^sum(1<<i for i in (1,4,6,8))
    # 18 = proposed row, 19..21 = three shared companions, 22 = one-sided vertex.
    ids={p:i+1 for i,p in enumerate(e for e in combinations(range(23),2) if e[1]>=18)}
    cs=[]
    for size,red in ((4,True),(5,False)):
        for q in combinations(range(23),size):
            c=[]
            for i,j in combinations(q,2):
                if j<18:
                    if (j in g[i])!=red:break
                else:c.append(-ids[i,j] if red else ids[i,j])
            else:cs.append(c)
    def signed(p,val):return ids[p] if val else -ids[p]
    base=[ids[i,j] for i in [17,18] for j in range(19,22)]+[-ids[i,j] for i,j in combinations(range(19,22),2)]
    hist=Counter(); profile={}
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        def query(r):
            if r not in profile:
                row=[signed((i,18),r>>i&1) for i in range(18)]
                profile[r]=tuple(tuple(k for k in range(4) if s.solve(assumptions=row+base+
                    [signed((i,22),i==side) for i in (17,18)]+[signed((19+j,22),j<k) for j in range(3)])) for side in (17,18))
            return profile[r]
        for r in rs:hist[query(r)]+=1
        rest=ref^sum(1<<i for i in (1,6,8));rest &=~((1<<3)|(1<<4))
        for i in range(4):print('bits 3,4',i&1,i>>1,query(rest|((i&1)<<3)|((i>>1)<<4)))
    good=profile[known_good];print('good profile',good,'legal population',len(rs),'same profile',hist[good],'contain it',sum(v for (a,b),v in hist.items() if set(a)>=set(good[0]) and set(b)>=set(good[1])));print(hist)
    from check_five_row_depth import clauses, IDS
    mutual=IDS[22,23]; stages=Counter()
    unit=[(1 if pat&b else -1)*IDS[i,j] for j,pat in zip(range(19,24),(3,3,3,1,2)) for i,b in ((17,1),(18,2))]
    for r in rs:
        if not all(profile[r]):continue
        h=[t.copy() for t in g]+[{i for i in range(18) if r>>i&1}]
        for i in h[-1]:h[i].add(18)
        cc=clauses(h);flags=[]
        for k in (0,2,5):
            with Solver(name='cadical195',bootstrap_with=[c for dep,c in cc if dep<=k or not any(abs(x)==mutual for x in c)]) as solver:
                flags.append(solver.solve(assumptions=unit))
        stages[tuple(flags)]+=1
        if flags[1]:print('passing pair test:',[i for i in range(18) if (ref^r)>>i&1],flags)
    print('shared triple, compatible pair, full joint tests:',stages)

if __name__=='__main__':run()
