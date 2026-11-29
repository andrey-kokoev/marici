"""Compile coordinate classes by SAT implications, not by listing legal supports.
Inputs to the two-move readout must be individually legal. Independent supports and the child oracle are used only to score the compiled readout.
"""
from itertools import combinations,product
from pysat.solvers import Glucose4
from r37_future_equivalence import SRC,decode,induce,independent_sets,options,future

def bits(m):return [i for i in range(m.bit_length()) if m>>i&1]
def compile_axes(a):
    I=independent_sets(a);n=len(a);clauses=[[-i-1,-j-1] for i,j in combinations(range(n),2) if a[i]>>j&1]+[[i+1 for i in bits(q)] for q in I if q.bit_count()==6];groups=[]
    with Glucose4(bootstrap_with=clauses) as solver:
        sat=lambda *l:solver.solve(assumptions=list(l));assert sat()
        for i in range(n):
            if not sat(i+1):continue
            for G in groups:
                j=G[0];
                if not sat(i+1,-j-1) and not sat(j+1,-i-1):G.append(i);break
            else:groups.append([i])
    ms=[sum(1<<i for i in G) for G in groups];proj=lambda s:sum(1<<k for k,g in enumerate(ms) if s&g)
    F={proj(q) for q in I if q.bit_count()==5};demands=sorted(q for q in F if not any(p!=q and (q&p)==p for p in F));return ms,proj,demands

def disjoint(blade1,blade2):return not blade1&blade2 # zero-overlap basis blades have NONzero exterior product, including the scalar blade

def audit(a):
    groups,proj,D=compile_axes(a);L=options(a);assert L;expected=future(a,L);count=0
    for s,t in product(L,repeat=2):
        x,y=proj(s),proj(t)
        for b in (0,1):
            ok=disjoint(x,y) if b else all(not(disjoint(x,d) and disjoint(y,d)) for d in D)
            assert ok==((t|b<<len(a)) in expected[s]);count+=1
    return groups,D,count
if __name__=='__main__':
    rows=SRC.read_text().splitlines();mx=0;cnt=0;cases=0
    for rec,deletions in [(0,[(0,14),(0,3)]),(2,[(0,1),(0,2),(0,3),(0,4)])]:
        for d in deletions:
            V=[i for i in range(22) if i not in d];a=induce(decode(rows[rec]),V);L=options(a)
            choices=[None]
            if rec==0:choices.append((9,20) if d==(0,14) else (1,2))
            else:choices+=list(combinations(V,2))
            for edge in choices:
                b=a.copy()
                if edge:
                    i,j=map(V.index,edge);b[i]^=1<<j;b[j]^=1<<i
                    if options(b)!=L:continue
                G,D,n=audit(b)
                if len(G)>max(8,mx):print('over eight',rec,d,edge,len(G))
                mx=max(mx,len(G));cnt+=n;cases+=1
                if rec==0:print(d,edge,'axes',[[V[i] for i in bits(g)] for g in G],'demands',[bits(m) for m in D]);
    print('parent cases',cases,'maximum dimension',mx,'ordered marked verdicts',cnt)
