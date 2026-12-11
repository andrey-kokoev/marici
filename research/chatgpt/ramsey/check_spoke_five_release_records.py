"""Keep full contacts, not only the five viable spoke omission sets.
Enumerate the ordered cheap row and switched companion separately. Two rows
can share a mutual color iff no common old triangle of that color is present.
Then test all actual legal 30s for unrestricted extension by one more row."""
from itertools import combinations as K
from collections import Counter,defaultdict
from pysat.solvers import Solver
from check_release_shadow_triangles import rowsolver,run

def enum(g,F,d,first):
    s,v=rowsolver(g,F,d);L=[]
    with s:
        while s.solve(assumptions=[v[i] for i in first]):
            z=set(s.get_model());r=frozenset(i for i in v if v[i] in z);L.append(r);s.add_clause([v[i]*(-1 if i in r else 1) for i in v])
    return sorted(L,key=sorted)

def audit():
    g=run((3,5),False);V=set(range(28));F=set.intersection(*g[24:]);X=enum(g,F,6,[]);Y=enum(g,F,7,[25]);groups=defaultdict(list);pairs=Counter();cover=defaultdict(set);success=Counter();ranges=defaultdict(list);Z=defaultdict(set)
    # One solver for the prospective third row. Each old triple plus X or Y
    # makes a four, and each old pair plus both makes a four if XY agrees.
    base=[];tt={};ee={}
    for b in (False,True):
        mono=lambda t:all((j in g[i])==b for i,j in K(t,2));tt[b]=[frozenset(t) for t in K(sorted(V),3) if mono(t)];ee[b]=[frozenset(t) for t in K(sorted(V),2) if mono(t)];base += [[(i+1)*(-1 if b else 1) for i in q] for q in K(sorted(V),4) if mono(q)]
    def side(r,b):return r if b else V-r
    def clause(q,b):return [(i+1)*(-1 if b else 1) for i in q]
    verdict={};XS=set(X);YS=set(Y)
    for y in Y:
        D=tuple(sorted(F-y));groups[D].append(y);k=0
        for x in X:
            for b in (False,True):
                share=side(x,b)&side(y,b)
                if any(t<=share for t in tt[b]):continue
                k+=1;cover[D].add(x);pairs[D]+=1
                cs=base.copy()
                for u,r in [(28,x),(29,y)]:
                    for c in (False,True):cs.extend(clause(t|{u},c) for t in tt[c] if t<=side(r,c))
                cs.extend(clause(e|{28,29},b) for e in ee[b] if e<=share)
                with Solver(name='cadical195',bootstrap_with=cs) as s:
                    ok=s.solve();verdict[x,y,b]=ok
                    if ok:success[D]+=1;Z[D].add(x)
        ranges[D].append(k)
    print('X, Y',len(X),len(Y))
    for D in sorted(groups):print(D,'rows',len(groups[D]),'compatible first rows',len(cover[D]),'wiring range per row',min(ranges[D]),max(ranges[D]),'legal 30s',pairs[D],'admit 31',success[D],'first rows reaching 31',len(Z[D]))
    for D in sorted(groups):
        piv=Counter();ex=None;alt=0
        for (x,y,b),ok in verdict.items():
            if not ok or y not in groups[D]:continue
            if verdict.get((x,y,not b)) is False:alt+=1
            for i in V-F:
                z=y^{i}
                if verdict.get((x,z,b)) is False:
                    piv[i]+=1
                    if ex is None:ex=(sorted(x),sorted(y),b,i)
        byx=defaultdict(set)
        for (x,y,b),ok in verdict.items():
            if y in groups[D]:byx[x].add(ok)
        print('mask',D,'decisive single Y contacts',dict(piv),'mutual link decisive cases',alt,'ambiguous with X and D fixed',sum(len(t)>1 for t in byx.values()))
    extend=set.union(*Z.values()); print('distinct first rows reaching 31',len(extend)); opts=[]
    vary=sorted(set.union(*(set(x) for x in X))-set.intersection(*(set(x) for x in X)))
    for k in range(len(vary)+1):
        for q in K(vary,k):
            patterns={tuple(u in x for u in q) for x in extend}
            if all(tuple(u in x for u in q) not in patterns for x in XS-extend):opts.append((q,{tuple(u in x for u in q) for x in XS-extend}))
        if opts:break
    print('first minimum discriminator of any legal 31',opts[0],'ties',len(opts))
if __name__=='__main__':audit()
