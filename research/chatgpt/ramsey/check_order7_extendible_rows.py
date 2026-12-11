"""Enumerate both new rows at fixed target without changing old incidences."""
from itertools import combinations
from ramsey_forward_constructor import forward_stages


def extensions(g):
    n=len(g)
    for mask in range(1<<n):
        r={i for i in range(n) if mask>>i&1}
        if any(j in g[i] for i,j in combinations(r,2)):continue
        if any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(set(range(n))-r,3)):continue
        yield r,[v|({n} if i in r else set()) for i,v in enumerate(g)]+[r]


def audit():
    ref=list(forward_stages(3,4,2))[-1];g=[v&set(range(6)) for v in ref[:6]]
    for r,h in extensions(g):
        rows=[q for q,_ in extensions(h)];print(sorted(r),len(rows),[sorted(q) for q in rows])

if __name__=='__main__':audit()
