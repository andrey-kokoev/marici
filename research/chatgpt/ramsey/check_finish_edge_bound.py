"""Post-construction theorem for fixed prepared prefixes. Not a build selector.
No finished graph is an input, and no final batch writer is called here.
Verify RUP certificates using pure Python. --generate needs python-sat.
"""
from itertools import combinations
from pathlib import Path
from test_seed_finish import prepared
from ramsey_forward_constructor import forward_stages
from check_seed_finish import seed_chart


def noncommon_formula(g,p,q,k):
    n=len(g);V=range(n+k)
    ids={e:j for j,e in enumerate((e for e in combinations(V,2) if e[1]>=n),1)}
    clauses=[(-ids[p,v],-ids[q,v]) for v in V[n:]]
    # All links involving the hypothetical vertices are free, even links
    # among themselves. Exclude precisely the two forbidden monochrome sets.
    for size,color in ((4,True),(5,False)):
        for Q in combinations(V,size):
            edges=list(combinations(Q,2))
            if any((b in g[a])!=color for a,b in edges if b<n):continue
            clauses.append(tuple((-1 if color else 1)*ids[e] for e in edges if e in ids))
    return clauses


def masks(lits):
    p=m=0
    for v in lits:
        if v>0:p|=1<<v
        elif v<0:m|=1<<-v
        else:raise ValueError('embedded zero')
    return p,m


def rup(db,p,m):
    # Falsify the proposed clause, then deduce units until conflict.
    true,false=m,p
    if true&false:return True
    while True:
        start=true|false
        for a,b in db:
            if a&true or b&false:continue
            free=(a|b)&~(true|false)
            if not free:return True
            if free&(free-1):continue
            if free&a:true|=free
            else:false|=free
        if start==true|false:return False


def verify(clauses,lines):
    db=[masks(c) for c in clauses];count=0
    for line in lines:
        if line.startswith('d '):continue  # keeping proved clauses is sound
        *lits,end=map(int,line.split()); assert end==0
        a,b=masks(lits)
        if not rup(db,a,b):raise ValueError(f'failed RUP step {count+1}')
        count+=1
        if not lits:return count
        db.append((a,b))
    raise ValueError('missing empty clause')


def check(generate=False):
    _,_,g=forward_stages(3,4,2);A=set(range(8));edge=(0,1)
    for name,S in [('seed',set(range(5))),('reflected',{0,1,2,4,6})]:
        for t,k in [((3,5),4),((4,4),2)]:
            h,entry,first=prepared(g,S,edge,t)
            chart=seed_chart(h,A,S,edge[1],entry,first);p,q=chart.p,chart.q
            assert q in h[p]
            cs=noncommon_formula(h,p,q,k)
            file=Path(__file__).with_name('finish_edge_proofs')/f'{t[0]}{t[1]}-{name}.rup'
            if generate:
                from pysat.solvers import Solver
                with Solver(name='glucose4',with_proof=True,bootstrap_with=cs) as sl:
                    assert not sl.solve();lines=sl.get_proof()
                file.parent.mkdir(exist_ok=True);file.write_text('\n'.join(lines)+'\n')
            steps=verify(cs,file.read_text().splitlines());common=4-len(h[p]&h[q])
            print(name,t,'prefix',len(h),'common <=',common,'noncommon <=',k-1,'RUP steps',steps)
            assert len(h)+common+k-1==24


if __name__=='__main__':
    import sys
    check('--generate' in sys.argv)
