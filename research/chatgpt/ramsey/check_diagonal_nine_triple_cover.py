"""Find small covers of same-sign pair collisions. Assume legal single seats
with X, but disable every second-five test involving BOTH seats. Add back
only named triples until contradiction. Delete redundant triples and check
that each remaining one is needed within this certificate."""
from itertools import combinations as K
from pysat.solvers import Solver
from check_finish_seat_necessity import parent

def check(sign):
    g=parent((4,4));X,A,B=20,21,22;V=range(23);fixed={(i,j):j in g[i] for i,j in K(range(20),2)};fixed.update({(18,v):True for v in (X,A,B)});fixed.update({(19,X):False,(13,X):True,(19,A):True,(19,B):True,(9,A):sign,(9,B):sign,(A,B):False});ids={e:i for i,e in enumerate((e for e in K(V,2) if e not in fixed),1)};cs=[];gates={}
    for k,b in [(4,True),(5,False)]:
        for q in K(V,k):
            es=list(K(q,2));
            if any(fixed.get(e,b)!=b for e in es):continue
            cl=[(-1 if b else 1)*ids[e] for e in es if e in ids]
            if not b and q[-2:]==(A,B):
                t=len(ids)+len(gates)+1;gates[t]=q[:-2];cl.append(-t)
            cs.append(cl)
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        assert s.solve() and not s.solve(assumptions=list(gates));core=sorted(s.get_core());
        for t in core.copy():
            if t in core and not s.solve(assumptions=[u for u in core if u!=t]):core=sorted(s.get_core())
        assert not s.solve(assumptions=core) and all(s.solve(assumptions=[u for u in core if u!=t]) for t in core)
        print('9 first?',sign,'cover',len(core),[gates[t] for t in core]);
if __name__=='__main__':
    for sign in (False,True):check(sign)
