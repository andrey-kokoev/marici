"""External diagnostic on five proposed newcomers; never used to choose writes."""
from itertools import combinations, permutations
from pysat.solvers import Solver
from check_reserved_contact_rows import reserve
from check_live_contact_guard import trial

N=19; T=24
PAIRS=list(combinations(range(N,T),2))
IDS={p:i+1 for i,p in enumerate(p for p in combinations(range(T),2) if p[1]>=N)}

def inputs():
    full,_=trial(17)
    p=[s&set(range(18)) for s in full[:18]]
    joint=reserve(p,17,False)
    for name,h in [('original',full),('joint',joint),('successful',full)]:
        g=[s&set(range(N)) for s in h[:N]]
        if name=='successful':
            for j in (1,4,6,8):g[j]^={18};g[18]^={j}
        yield name,g


def clauses(g):
    cs=[]
    for k,color in ((4,True),(5,False)):
        for group in combinations(range(T),k):
            c=[]
            for i,j in combinations(group,2):
                if j<N:
                    if (j in g[i])!=color:break
                else:c.append(-IDS[i,j] if color else IDS[i,j])
            else:cs.append((sum(v>=N for v in group),c))
    return cs


def type_reps():
    ee=list(combinations(range(5),2));ind={p:i for i,p in enumerate(ee)};seen=set()
    for m in range(1024):
        if m in seen:continue
        es=[p for i,p in enumerate(ee) if m>>i&1]
        for perm in permutations(range(5)):
            seen.add(sum(1<<ind[tuple(sorted((perm[i],perm[j])))] for i,j in es))
        yield m


def run(g):
    cs=clauses(g); types=list(type_reps()); hist={m:0 for m in types}; summaries=[]
    for depth in range(2,6):
        with Solver(name='cadical195',bootstrap_with=[c for k,c in cs if k<=depth]) as s:
            for m,d in list(hist.items()):
                if depth>2 and d!=depth-1:continue
                a=[(1 if m>>i&1 else -1)*IDS[p] for i,p in enumerate(PAIRS)]
                if s.solve(assumptions=a):hist[m]=depth
        summaries.append(sum(d==depth for d in hist.values()))
    return summaries, {m:d for m,d in hist.items() if d>=3}

def pivot_profiles(g,depth):
    # For the compared prefixes every legal row hits 17 or 18 in the first class.
    from check_guard_row_pairs import row_masks
    assert all(r & (3<<17) for r in row_masks(g))
    with Solver(name='cadical195',bootstrap_with=[c for k,c in clauses(g) if k<=depth]) as s:
        profiles=[]
        for p in range(6):
            for q in range(6-p):
                profile=[1]*p+[2]*q+[3]*(5-p-q)
                units=[(1 if t&b else -1)*IDS[i,j] for j,t in zip(range(19,24),profile) for i,b in ((17,1),(18,2))]
                if s.solve(assumptions=units):profiles.append((p,q,5-p-q))
        return profiles

if __name__=='__main__':
    for name,g in inputs():print(name,*run(g),flush=True)
