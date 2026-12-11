"""Check the residual 12-label side of a putative regular (3,6) join on 18."""
from itertools import combinations, product


def check():
    # B has singleton supports 0..3, and eight doubleton supports 4..11.
    cycle = [(0,1),(1,2),(2,3),(0,3)]
    supports = [{i} for i in range(4)] + [set(t) for t in cycle+[(i,4) for i in range(4)]]
    pairs = [(i,j) for i,j in combinations(range(4,12),2) if supports[i].isdisjoint(supports[j])]
    assert len(pairs)==10
    margins=0; passing=0; failures=[]
    for qq in combinations(pairs,8):
        edges=set(cycle+list(qq)); options=[]
        for q in range(4,12):
            need=3-sum(q in e for e in qq)
            options.append(combinations([i for i in range(4) if i not in supports[q]],need))
        for rows in product(*options):
            if any(sum(i in r for r in rows)!=2 for i in range(4)):continue
            margins+=1
            joined=edges|{(i,q) for q,row in enumerate(rows,4) for i in row}
            if any(all(e in joined for e in combinations(t,2)) for t in combinations(range(12),3)):continue
            if any(all(e not in joined for e in combinations(t,2)) for t in combinations(range(12),5)):continue
            passing+=1
            witness=next(t for k in range(1,5) for t in combinations(range(12),k) if all(e not in joined for e in combinations(t,2)) and len(set.union(*(supports[i] for i in t)))<k)
            failures.append((len(witness),len(set.union(*(supports[i] for i in witness)))))
    print('degree-compatible:',margins,'internally legal:',passing,'(independent labels, neighbors):',failures)
    assert passing==4 and len(failures)==passing

if __name__=='__main__':check()
