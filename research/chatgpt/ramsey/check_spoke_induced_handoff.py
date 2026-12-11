"""Can a proper induced part of the spoke finish record force the four
first contacts? Erase old vertices, not just one inference step. Preserve F
and its cost accounting. Propagate clique bounds on the remaining set."""
from check_spoke_role_budget_layers import F,V,v,pins,K,known,records
from collections import Counter
A={9,18,21,23}
def infer(U):
    P={e:b for e,b in pins.items() if set(e)<=U};clauses=[]
    for vs,k,b in [(U&set(range(24)),4,True),(U,5,True),(U,5,False)]:
        for q in K(sorted(vs),k):
            if b and k==5 and q[-1]<24:continue
            es=list(K(q,2));
            if all(P[e]==b for e in es if e in P):clauses.append((b,[e for e in es if e not in P]))
    while True:
        n=len(P)
        for b,es in clauses:
            if any(P[e]!=b for e in es if e in P):continue
            un=[e for e in es if e not in P];assert un
            if len(un)==1:P[un[0]]=not b
        if len(P)==n:return P
def budget_query(U,targets=A):
    from pysat.solvers import Solver
    from pysat.card import CardEnc
    import itertools
    P={e:b for e,b in pins.items() if set(e)<=U};N=U|{28};vs={e:i for i,e in enumerate((e for e in K(sorted(N),2) if e not in P),1)};cs=[]
    for S,k,b in [(U&set(range(24)),4,True),(N,5,True),(N,5,False)]:
        for q in K(sorted(S),k):
            if b and k==5 and q[-1]<24:continue
            es=list(K(q,2))
            if all(P[e]==b for e in es if e in P):cs.append([(-1 if b else 1)*vs[e] for e in es if e not in P])
    cs+=CardEnc.atmost([-vs[i,28] for i in F],6,top_id=max(vs.values())).clauses
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        assert s.solve();return {i for i in targets if not s.solve(assumptions=[-vs[i,28]])}
if __name__=='__main__':
    from check_spoke_role_writer import y
    U=V-{13};assert 13 not in F and 13 in y
    P=infer(U);L=records(P);fixed={18,21,23};assert all(fixed<=h and (9 in h or {7,11}<=h) for d,h,m in L)
    rem=[q for q in K(sorted(V-y-fixed),3) if not any(P.get(e) is True for e in K(q,2))];assert rem==[(7,8,9),(7,9,22),(8,9,11)]
    assert all(all(set(q)&h for q in rem) for d,h,m in L);extra=[sorted(d) for d,h,m in L if 9 not in h]
    print('vertex 13 erased; unrecorded links left unread',len(v)-sum(e in P for e in v),'budget masks',len(L),'without 9 forced',extra,'residual triples',rem)
    assert budget_query(U)==fixed  # independent sharpness check, not used by propagation
