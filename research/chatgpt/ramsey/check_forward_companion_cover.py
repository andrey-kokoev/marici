"""Synthesize a fixed order-30 companion from first-row coverage promises.
Do not enumerate order-29 rows or use legal pairs as input. Every old second
triangle must be hit by the first row's promises or by the companion."""
from itertools import combinations as K
from check_release_shadow_triangles import rowsolver,run

def cliques(g,A,k,b):return [frozenset(q) for q in K(sorted(A),k) if all((j in g[i])==b for i,j in K(q,2))]
def spoke_core(g,F):
    V=set(range(28));T=cliques(g,F,3,True);four=[cliques(g,V,4,b) for b in (True,False)];core=V.copy();counts=[0,0]
    for k in range(7):
        for d in K(sorted(F),k):
            D=set(d);P=F-D
            if any(q<=P for q in T) or any(q<=D for q in four[1]):continue
            counts[0]+=1
            while not P&D:
                n=len(P)+len(D)
                for G,H,qs in ((P,D,four[0]),(D,P,four[1])):
                    for q in qs:
                        if len(q-G)==1:H.update(q-G)
                if n==len(P)+len(D):break
            if P&D or any(q<=P for q in four[0]) or any(q<=D for q in four[1]):continue
            core&=P;counts[1]+=1
    print('spoke masks before/after propagation',counts,'forced first',sorted(core));return core

def audit(route,d):
    g=run(route,False);V=set(range(28));F=set.intersection(*g[24:]);T=cliques(g,V,3,False)
    if route==(4,4):promises=[{5},{6,8},{6,10},{8,15},{10,14},{10,15}]
    else:
        anchors={9,18,21,23};assert anchors<=spoke_core(g,F);promises=[{u} for u in anchors]
    residual=[q for q in T if not any(p<=q for p in promises)];s,v=rowsolver(g,F,d+1)
    with s:
        s.add_clause([v[25],v[26]]);s.append_formula([[v[i] for i in q] for q in residual]);n=0
        while s.solve():
            model=set(s.get_model());y={i for i in V if v[i] in model};n+=1
            if n==1:print(route,'writer meets',sorted(y),'cost',len(F-y),'missed triangles',sum(not q&y for q in T),'uncovered by either record',sum(not q&y for q in residual))
            assert all(q&y or any(p<=q for p in promises) for q in T)
            s.add_clause([v[i]*(-1 if i in y else 1) for i in V])
    print('writers certified using just these promises',n);assert n>0
if __name__=='__main__':audit((4,4),4);audit((3,5),6)
