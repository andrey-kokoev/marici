"""Local decoding of diagonal links. Supply only pinned columns on an
induced vertex set, and the clique bounds. Ask about one missing link,
not an extension row or a full reconstruction."""
from itertools import combinations as K
from pysat.solvers import Solver
from check_release_shadow_triangles import run
G=run((4,4),False);V=set(range(28));R={3,12,14,18,19,*range(20,28)};E=[(6,8),(6,10),(8,15),(10,14),(10,15)]
# Precompute forbidden assignments consistent with all role signs. Record
# their vertex supports for induced-subgraph restrictions.
unknown={e:k for k,e in enumerate((e for e in K(range(28),2) if not set(e)&R),1)};clauses=[]
for n,k,b in [(24,4,True),(28,5,True),(28,5,False)]:
    for q in K(range(n),k):
        if b and k==5 and q[-1]<24:continue
        es=list(K(q,2));
        if all((j in G[i])==b for i,j in es if (i,j) not in unknown):clauses.append((set(q),[(-1 if b else 1)*unknown[e] for e in es if e in unknown]))
def forced(e,U):
    if set(e)&R:return True
    with Solver(name='cadical195',bootstrap_with=[c for q,c in clauses if q<=U]) as s:return not s.solve(assumptions=[unknown[e]])
if __name__=='__main__':
    C=[set(c) for q,c in clauses];
    def close(S):
        S=set(S)
        while True:
            live=[c-{-i for i in S} for c in C if not c&S]
            if not all(live) or S&{-i for i in S}:return None
            step={next(iter(c)) for c in live if len(c)==1}-S
            if not step:return S
            S|=step
    A=close(set());print('plain propagation',len(A),[e for e in E if e not in unknown or -unknown[e] in A]);
    def bad(S,d):
        T=close(S)
        if T is None:return True
        if d==0:return False
        return any(bad(T|{i},d-1) and bad(T|{-i},d-1) for i in set(unknown.values())-{abs(i) for i in T})
    for e in E:
        if e in unknown and -unknown[e] not in A:
            i=unknown[e];print('test first',e,'fails immediately',bad(A|{i},0),'fails with one further split',bad(A|{i},1),flush=True)
    # Does this partial read already derive which six old vertices to inspect?
    F=set.intersection(*G[24:]);PINS={e:(j in G[i]) for e in K(range(28),2) for i,j in [e] if e not in unknown};PINS.update({e:(i in A) for e,i in unknown.items() if i in A or -i in A});
    def mono(q,b):return all(PINS.get(e)==b for e in K(sorted(q),2))
    tris=[set(q) for q in K(sorted(F),3) if mono(q,True)];qs=[set(q) for q in K(range(28),4) if mono(q,False)];red=[set(q) for q in K(range(28),4) if mono(q,True)]
    for b in (25,26):
        good=[]
        for k in range(6):
            for d in K(sorted(F),k):
                D=set(d);p=(F-D)|{b};
                if any(t<=p for t in tris):continue
                M=D|{27}|set().union(*(q-p for q in red if len(q-p)==1));
                if not any(q<=M for q in qs):good.append(M)
        print('partial candidate count and guaranteed misses',b,len(good),sorted(set.intersection(*good)))
    for e in E:
        U=V.copy();assert forced(e,U)
        for i in sorted(V-set(e),key=lambda i:(i in R,i)):
            if forced(e,U-{i}):U.remove(i)
        print(e,'support',sorted(U),'seats',sorted(U&set(range(20,24))),flush=True)
