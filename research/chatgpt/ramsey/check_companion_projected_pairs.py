"""Forward projection: impose individual release budgets on two unknown rows.
Require a legal pair; ask which old second edges the first row now has to hit.
No classified rows or list of guessed obstruction edges is input. Gate mixed
five-cliques to isolate sufficient triples for each impossible mutual sign."""
from itertools import combinations as K
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from check_55_recursive_common_misses import run

def problem(g,F,d,b):
    n=len(g);x,y=n,n+1;v={(i,j):1+i+n*(j-n) for i in range(n) for j in (x,y)};hi=2*n;cs=[]
    for j,dj in ((x,d),(y,d+1)):
        code=CardEnc.atmost([-v[i,j] for i in F],dj,top_id=hi,encoding=EncType.seqcounter);hi=code.nv;cs.extend(code.clauses)
    for t in K(range(n),4):
        colors={j in g[i] for i,j in K(t,2)}
        if len(colors)==1:
            for j in (x,y):cs.append([v[i,j]*(-1 if True in colors else 1) for i in t])
    gates={}
    for t in K(range(n),3):
        if all((j in g[i])==b for i,j in K(t,2)):
            hi+=1;gates[hi]=t;cs.append([-hi]+[v[i,j]*(-1 if b else 1) for j in (x,y) for i in t])
    return Solver(name='cadical195',bootstrap_with=cs),v,gates

def audit():
    g=run((4,4),False);n=len(g);F=sorted(set.intersection(*g[24:]));pairs=set(K(range(n),2));out={}
    for b in (False,True):
        s,v,gates=problem(g,F,4,b);impossible=set();gg=list(gates)
        with s:
            for i,j in sorted(pairs):
                if j in g[i]:continue
                a=[-v[i,n],-v[j,n]]
                if s.solve(assumptions=a) and not s.solve(assumptions=a+gg):impossible.add((i,j))
            out[b]=impossible;print('mutual first?',b,'newly forbidden second pairs',len(impossible),flush=True)
    joint=out[0]&out[1];print('both',sorted(joint),flush=True)
    for b in (False,True):
        s,v,gates=problem(g,F,4,b)
        with s:
            for i,j in sorted(joint):
                a=[-v[i,n],-v[j,n]];assert not s.solve(assumptions=a+list(gates));core=sorted(z for z in s.get_core() if z in gates)
                for z in core.copy():
                    if z in core and not s.solve(assumptions=a+[u for u in core if u!=z]):core=sorted(u for u in s.get_core() if u in gates)
                print((i,j),b,'irredundant triple cover',len(core),[gates[z] for z in core],flush=True)
if __name__=='__main__':audit()
