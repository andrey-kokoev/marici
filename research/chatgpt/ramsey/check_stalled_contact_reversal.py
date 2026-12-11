"""Read actual prefix obligations both by clique and by their shared pending link."""
from collections import Counter
from check_live_contact_guard import cliques, trial, bad


def probe(n):
    g,_=trial(n);d=n==13; N=len(g)
    needs=cliques(g,4 if d else 3,not d);limits=cliques(g,3 if d else 4,d)
    inner=Counter(v for q in needs if min(q)>=n for v in q)
    req=Counter(v for q in needs for v in q);lim=Counter(v for q in limits for v in q)
    key=lambda v:(-inner[v],-req[v],lim[v],v);p=min(inner,key=key) if inner else None
    order=sorted(range(N),key=lambda v:(-inner[v],p is not None and ((v in g[p])==d),*key(v)[1:]))
    # A signed clause (D,U) requires some vertex in D to receive D or some vertex in U to receive U.
    basic=[(q,frozenset(),('need',q)) for q in needs]+[(frozenset(),q,('limit',q)) for q in limits]
    derived={}
    for a in needs:
        for b in limits:
            if len(a&b)==1:
                v,=a&b;derived.setdefault((a-{v},b-{v}),(v,a,b))
    short={}
    for family,other,sign in ((limits,needs,False),(needs,limits,True)):
        extensions={}
        for q in family:
            for v in q:extensions.setdefault(q-{v},set()).add(v)
        for core,forced in extensions.items():
            for q in other:
                if q<=forced:
                    short[core,sign]=(core,q);break
    def run(mixed):
        clauses=basic+([(a,b,why) for (a,b),why in derived.items()] if mixed else [])
        if mixed==2:
            clauses=[(core if sign else frozenset(),frozenset() if sign else core,why) for (core,sign),why in short.items()]+clauses
        D=set();U=set();trace=[]
        while len(D|U)<N:
            forced=[]
            for a,b,why in clauses:
                if D&a or U&b:continue
                x=a-U;y=b-D
                if not(x or y):return None,trace,why
                if len(x)+len(y)==1:forced.append((next(iter(x or y)),bool(x),why))
            if forced:
                v,select,why=forced[0]
            else:
                v=next(v for v in order if v not in D|U)
                select=any(v in q and not D&q for q in needs) and not any(v in q and q-{v}<=D for q in limits);why='default'
            (D if select else U).add(v);trace.append((v,select,why))
        if any(not(D&a or U&b) for a,b,_ in clauses):return None,trace,'final conflict'
        red=D if d else U;h=[set(r) for r in g]+[red]
        for i in red:h[i].add(N)
        assert bad(h,N) is None
        return sorted(red),trace,None
    for mixed in (0,1,2):
        row,trace,err=run(mixed); print(N,'with shared-link clauses',mixed,'row',row,'conflict',err,'trace',trace)

if __name__=='__main__':probe(13);probe(17)
