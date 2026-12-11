"""Finish the common-detector question, not just the unrestricted test count.
For a two-blue-test cover require the first named blue test to reject every
trial passing all first tests. Two blue tests covering all starting trials
imply that there is no trial passing all second tests (so the required
common first test is vacuous). Opposite-class pairs need no extra check.
"""
from check_two_two_minimum import SECTORS,PATH,ypairs,frame,prep,omit_four,blocker,certified_unsat
from check_colour_exceptions import blue_hosts
from check_split_first import constraints,combinations
from pysat.solvers import Solver
import json


def pair_block(t,f,I,a,L):
    if any(len(q)==3 for q in t):return blocker(t,f,I,a,L)
    q,v=t;guard=[]
    for u in t:
        for e in combinations(u,2):
            if e in f:assert not f[e]
            else:guard.append(I[e])
    d={(i,23):a+i+1 for i in range(23)};ids={**I,**d};selector=a+24
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl in L]
    cs.append(guard+[d[i,23] for i in q]);cs.append(guard+[selector]+[d[i,23] for i in v]);
    for cl,w in constraints(range(24),f):
        if w[-1]==23 and len(w)==4 and w[1]>=15:cs.append(guard+[-selector]+[(1 if b else -1)*ids[e] for e,b in cl])
    return cs,selector


def candidates(F):
    L=constraints(range(24),F);ds=set()
    with Solver(bootstrap_with=[[(1 if b else -1)*(e[0]+1) for e,b in cl] for cl,w in L if w[1]<15]) as s:
        for m in s.enum_models():
            r={i for i in range(23) if i+1 in m};ds.add(frozenset(w[:-1] for cl,w in L if all((e[0] in r)!=b for e,b in cl)))
    common=set.intersection(*(set(d) for d in ds if all(len(q)==4 for q in d)))
    for q in sorted(common):
        rest=[set(d) for d in ds if q not in d]
        if rest and (ts:=set.intersection(*rest)):return [q,min(ts)]


def setup(k,ts):
    f,C,I,a,L=prep(ypairs(frame())[k]);
    for B in blue_hosts():
        if all(B[e]==b for e,b in f.items()):C.append([i*(-1 if B[e] else 1) for e,i in I.items()])
    for t in ts:
        cs,a=pair_block(t,f,I,a,L);C.extend(cs)
    return f,C,I,a,L


EXTRA={65:[],99:[[(13,15,19,22),(0,15,16,17)]],117:[],
       137:[[(13,15,16,19),(1,15,18,21)]],165:[[(13,15,16,21),(1,15,18,20)]],
       187:[[(14,17,20,22),(2,16,19)],[(13,15,16,20),(2,16,21)]]}


def check():
    from check_split_first import host
    for b in (False,True):
        F=host();F[9,20]=b;F[18,22]=False;L=constraints(range(24),F)
        with Solver(bootstrap_with=[[(1 if c else -1)*(e[0]+1) for e,c in cl] for cl,w in L if w[1]<15]) as s:
            for m in s.enum_models():
                row={i for i in range(23) if i+1 in m};bad={w[:-1] for cl,w in L if all((e[0] in row)!=c for e,c in cl)}
                if all(len(q)==3 for q in bad):assert (1,16,19) in bad
                if all(len(q)==4 for q in bad):assert (13,15,16,21) in bad
                assert bad.intersection({(1,16,19),(13,15,16,21),(12,15,20)})
    menus=json.loads(PATH.read_text());total=0
    assert set(EXTRA)=={k for k in SECTORS if any(all(len(q)==4 for q in t) for t in menus[str(k)])}
    for k,ex in EXTRA.items():
        f,C,I,a,L=setup(k,menus[str(k)]+ex);n=certified_unsat(C);total+=n
        print('directed sector',k,'RUP additions',n,flush=True)
    print('directed total',total)

if __name__=='__main__':check()
