"""Project obligations onto single degree-limited rows, with triangle constraints.
Enumerates local row options, never assignments to a complete graph.
"""
from collections import Counter
from itertools import combinations
from check_38_rotating_supports import profiles
from check_38_support_cuts import check


def joint(s,edges,clauses,allowed,red,on_stable=None):
    endpoints={b:e for e,b in edges.items()}
    n=len(s); start=red.bit_count(); allstars=[sum(b for pair,b in edges.items() if v in pair) for v in range(n)]
    while True:
        want=red; can=allowed
        # Classify residual obligations that must be met by a single row.
        rows=[set() for _ in s]; forced=0
        for c in clauses:
            if c&red:continue
            a=c&allowed
            if not a:return ('impossible',start)
            b=a&-a
            if a==b:forced|=b
            for v in endpoints[b]:
                if not(a&~allstars[v]):rows[v].add(a)
        domains=[[] for _ in s] if on_stable else None
        for v,star in enumerate(allstars):
            choices=[(w,edges[min(v,w),max(v,w)]) for w in range(n) if w!=v]; rows_v=sorted(rows[v],key=int.bit_count)
            required=[(w,b) for w,b in choices if b&(red|forced)]
            opt=[(w,b) for w,b in choices if b&allowed and not b&(red|forced)]
            cap=7-s[v].bit_count()-len(required);base=sum(b for _,b in required)
            both=star;either=0;seen=False
            def test(selected):
                nb=[w for w,_ in selected];mask=sum(b for _,b in selected)
                if any(not mask&r for r in rows_v):return False
                if any(edges[min(i,j),max(i,j)]&(red|forced) for i,j in combinations(nb,2)):return False
                # Any subset of these neighbors is blue. It cannot join enough
                # outside arms to make eight; the root itself also joins them.
                for t in range(2,len(nb)+1):
                    for group in combinations(nb,t):
                        u=0
                        for i in group:u|=s[i]
                        if u.bit_count()<t or t>=7:return False
                return True
            for k in range(min(cap,len(opt))+1):
                for add in combinations(opt,k):
                    mask=base|sum(b for _,b in add)
                    if test(required+list(add)):
                        seen=True;both &= mask;either |= mask
                        if on_stable:domains[v].append(sum(1<<w for w,_ in required+list(add)))
                if not on_stable and seen and either==(star&allowed) and both==base:break
            if not seen:return ('impossible',start)
            want|=both;can &= ~star|either
        if want&~can:return ('impossible',start)
        if (want,can)==(red,allowed):
            if on_stable:return on_stable(s,edges,clauses,allowed,red,domains)
            return ('open',start,red.bit_count(),allowed.bit_count())
        red,allowed=want,can

if __name__=='__main__':
    out=Counter()
    profiles(6,lambda s:out.update([check(s,joint)]));print(sorted(out.items()))
