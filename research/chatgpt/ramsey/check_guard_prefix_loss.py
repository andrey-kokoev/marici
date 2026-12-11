"""Continue the live guard via residual clique obligations; audit the other prefix separately."""
from check_live_contact_guard import trial, cliques, bad, audit_stop


def pressure_row(g,n,d):
    needs=[set(q) for q in cliques(g,4 if d else 3,not d)]
    limits=[set(q) for q in cliques(g,3 if d else 4,d)]
    future=[q for q in needs if min(q)>=n]
    if not future:return None
    pivot=min(min(q) for q in future)
    available=set(range(len(g))); chosen=set()
    while available:
        if any(not q for q in needs+limits):return None
        def score(v,groups):return tuple(sum(v in q and len(q)==k for q in groups) for k in range(1,5))
        if pivot in available:v,select=pivot,True
        else:
            scores={v:(score(v,needs),score(v,limits)) for v in available}
            v=max(available,key=lambda v:(max(scores[v]),min(scores[v]),-v))
            select=scores[v][0]>=scores[v][1]
        available.remove(v)
        if select:
            chosen.add(v);needs=[q for q in needs if v not in q];limits=[q-{v} for q in limits]
        else:
            limits=[q for q in limits if v not in q];needs=[q-{v} for q in needs]
    if needs or limits:return None
    return chosen if d else set(range(len(g)))-chosen

if __name__=='__main__':
    g,_=trial(13)
    while (s:=pressure_row(g,13,True)) is not None:
        v=len(g);g.append(s)
        for w in s:g[w].add(v)
        print('append',v,sorted(s));assert bad(g,v) is None
    print('stopped',len(g),'next rows by number of D contacts with newcomers',audit_stop(g,13))
    g,_=trial(17)
    for k in (18,19):
        p=[s & set(range(k)) for s in g[:k]]
        print(k,audit_stop(p,17))
    assert 18 in g[17]
