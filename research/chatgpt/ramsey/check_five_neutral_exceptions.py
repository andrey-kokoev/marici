"""The two families requiring three tests with one hit at y and two at p."""
from itertools import combinations
from check_three_necessary import base,matrix,host as first_host,legal,constraints
from check_trace_switches import traces,LATE


def exception(j,bit):
    if j in (25,26):
        f=first_host();f[0,15]=j==26;e=(16,22)
    else:
        assert j in (33,37);f=matrix(base()[0]);f[7,14]=False
        rs=[(0,1,3,5,7,10,12,14),(1,3,5,6,7,11,13),(0,4,5,7,8,9,10,13),
            (2,6,7,8,9,10,11,12,16),(1,2,5,7,8,10,11),(1,2,4,5,9,12,15,16,18,19),
            (0,2,4,5,6,8,11,12,15,17),(0,2,3,4,7,9,11,18,19)]
        for k,r in enumerate(rs,15):f.update({(i,k):i in r for i in range(k)})
        f[2,15]=j==37;e=(18,20)
    f[e]=bit;return f,e


def failures(f):
    legal(f,23);L=constraints(range(24),f);bad=set()
    for r,h,b,pairs in traces(f):
        free=set(LATE)-h-b
        for k in range(len(free)+1):
            for pick in combinations(free,k):
                tail=h|set(pick)
                if any(not tail.intersection(pair) for pair in pairs):continue
                row=r|tail;ds=frozenset(q for cl,q in L if all((e[0] in row)!=v for e,v in cl))
                assert ds and all(q[-1]==23 and q[1]>=15 for q in ds);bad.add(ds)
    return sorted(bad,key=lambda d:(len(d),sorted(d)))


def direct():
    for j in (25,26,33,37):
        for bit in (False,True):
            f,_=exception(j,bit);D=failures(f)
            # Any putative cover must reject a row with the smallest set
            # of failures. No test rejects all rows left by that choice.
            for q in D[0]:
                rest=[set(d) for d in D if q not in d];assert rest and not set.intersection(*rest)
            from check_trace_switches import forced
            S=(14,17,22);T=(2,18,20) if j in (25,26) else (1,16,20)
            assert set(S)<=forced(list(traces(f)))[1]
            assert all(not f[e] for e in combinations(S,2)) and all(f[e] for e in combinations(T,2))
            assert [i for i in range(23) if i not in S and all(not f[tuple(sorted((i,k)))] for k in S)]==list(T)
            checks={tuple(sorted((*S,i,23))) for i in T[1:]}|{(*T,23)}
            assert all(checks&d for d in D)
            print(j,bit,'exactly three tests; missed triple',S,'common misses',T)


def completeness():
    import json
    from check_one_y_menus import path,prep,blocker,certified_unsat
    M=json.loads(path(2).read_text());keys={25,26,33,37};total=0
    assert {int(k) for k,v in M.items() if any(len(t)>2 for t in v)}==keys
    for j in sorted(keys):
        f,C,I,a,L=prep(2,j);G,e=exception(j,False);assert all(G[k]==b for k,b in f.items())
        C.append([i*(-1 if G[k] else 1) for k,i in I.items() if k!=e]);ts=[t for t in M[str(j)] if len(t)==2]
        if j in (25,26):ts.extend([[(13,15,20,22),(6,17,18,19)],[(0,20,21),(13,15,18,19)]])
        for t in ts:
            cs,a=blocker(t,f,I,a,L);C.extend(cs)
        n=certified_unsat(C);print(j,'checked additions',n,flush=True);total+=n
    print('refinement RUP total',total)

if __name__=='__main__':
    import sys
    direct()
    if '--proof' in sys.argv:completeness()
