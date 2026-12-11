"""External fixed-prefix feasibility check. Run with uv run --with python-sat.
Sort the old-contact columns of new vertices; this only permutes new identities.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_live_contact_guard import trial,bad


def inspect(g,total,budget,reference=None,distance=None,project=False):
    if project and reference is None: raise ValueError('projection requires a named next row')
    n=len(g); pairs=[p for p in combinations(range(total),2) if p[1]>=n]; ids={p:i+1 for i,p in enumerate(pairs)}
    clauses=[];last=len(ids)
    for size,red in ((4,True),(5,False)):
        for group in combinations(range(total),size):
            vs=[]
            for i,j in combinations(group,2):
                if j<n:
                    if (j in g[i])!=red:break
                else:vs.append(-ids[i,j] if red else ids[i,j])
            else:clauses.append(vs)
    if reference is not None:
        from pysat.card import CardEnc
        diffs=[-ids[i,n] if i in reference else ids[i,n] for i in range(n)]
        bound=CardEnc.atmost(lits=diffs,bound=distance,top_id=last)
        clauses.extend(bound.clauses);last=max(last,bound.nv)
    for a in range(n+(reference is not None),total-1):
        prev=0
        for i in range(n):
            x,y=ids[i,a],ids[i,a+1]; cond=[-prev] if prev else []
            clauses.append(cond+[-x,y]);last+=1
            # Equal bits in an equal prefix imply the next prefix is equal.
            clauses.extend((cond+[x,y,last],cond+[-x,-y,last]));prev=last
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        seen=[]
        while True:
            s.conf_budget(budget);ans=s.solve_limited()
            if not ans:break
            m=set(s.get_model());h=[set(t) for t in g]+[set() for _ in range(total-n)]
            for (i,j),k in ids.items():
                if k in m:h[i].add(j);h[j].add(i)
            assert bad(h,n) is None
            if reference is not None:
                diff=sorted((h[n]&set(range(n)))^reference)
                print('changed contacts of next row',diff,flush=True)
            if not project:break
            seen.append(diff)
            s.add_clause([-ids[i,n] if i in h[n] else ids[i,n] for i in range(n)])
        if project:print('distinct repair rows:',len(seen),'complete:',ans is False,flush=True)
        return ans,s.accum_stats()['conflicts']

if __name__=='__main__':
    import sys
    branch,n,total,budget,*radius=map(int,sys.argv[1:]);g,_=trial(branch)
    ref=g[n]&set(range(n)) if radius else None
    g=[r&set(range(n)) for r in g[:n]]
    print(branch,n,total,radius,inspect(g,total,budget,ref,radius[0] if radius else None, bool(radius[1:])),flush=True)
