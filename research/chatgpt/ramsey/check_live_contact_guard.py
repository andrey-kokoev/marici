"""One pass over actual vertices for each row, on the two branch inputs."""
from collections import Counter
from check_batch_contact_repairs import branch, bad


def cliques(g, size, red):
    def extend(group, pool):
        if len(group)==size:
            yield frozenset(group); return
        for i,v in enumerate(pool):
            if len(group)+len(pool)-i<size: break
            yield from extend(group+(v,),[w for w in pool[i+1:] if (w in g[v])==red])
    return list(extend((),list(range(len(g)))))


def next_row(g,n,d):
    # The new D contacts must hit 'need' and must not contain any 'limit'.
    need=cliques(g,4 if d else 3,not d)
    limit=cliques(g,3 if d else 4,d)
    required_by=Counter(v for q in need for v in q)
    blocked_by=Counter(v for q in limit for v in q)
    pending=set(need); contacts=set()
    # Attend to threats entirely in the new part before mixed/old threats.
    inner=Counter(v for q in need if min(q)>=n for v in q)
    key=lambda v:(-inner[v],-required_by[v],blocked_by[v],v)
    pivot=min(inner,key=key) if inner else None
    order=sorted(range(len(g)),key=lambda v:(-inner[v],
        pivot is not None and ((v in g[pivot])==d), *key(v)[1:]))
    for v in order:
        if any(v in q for q in pending) and not any(v in q and q-{v}<=contacts for q in limit):
            contacts.add(v);pending={q for q in pending if v not in q}
    if pending:return None, min(tuple(sorted(q)) for q in pending)
    return contacts if d else set(range(len(g)))-contacts, None


def trial(n):
    g=branch(n);d=n==13
    while True:
        s,miss=next_row(g,n,d)
        if miss is not None: return g,miss
        v=len(g);g.append(s)
        for w in s:g[w].add(v)
        assert bad(g,v) is None

def audit_stop(g,n):
    # External count of possible next rows. The write rule never calls this.
    d=n==13; tests=[[] for _ in g]; counts=Counter()
    for size,col,hit in ((4 if d else 3,not d,True),(3 if d else 4,d,False)):
        for q in cliques(g,size,col):tests[max(q)].append((sum(1<<v for v in q),hit))
    def visit(i,chosen):
        if i==len(g):counts[(chosen>>n).bit_count()]+=1;return
        for s in (chosen,chosen|(1<<i)):
            if all((bool(s&m) if hit else s&m!=m) for m,hit in tests[i]):visit(i+1,s)
    visit(0,0)
    return dict(sorted(counts.items()))

if __name__=='__main__':
    for n in (13,17):
        g,q=trial(n); print(n,len(g),'newcomer adjacencies', [sorted((r if n==13 else set(range(i))-r)&set(range(n,i))) for i,r in enumerate(g) if i>=n], 'miss',q,'external next-row count by D contacts to newcomers',audit_stop(g,n))
