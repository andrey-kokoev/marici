"""Synthesize one cyclic rule on old five-bit contact traces for both routes.
SAT is a discovery step; verify the resulting signed graphs independently."""
from itertools import combinations
from pysat.solvers import Solver
from check_55_pentagon_batch import cliques,initial_pair,two_arm_step,run


def audit():
    p,_=two_arm_step(initial_pair());cy=[0,1]
    while len(cy)<5:cy.append(next(iter(p[cy[-1]]-{cy[-2]})))
    for turn in (1,2):
        cs=[];cases=[]
        for via in ((3,5),(4,4)):
            _,m,_=run(p,(0,1),via);V=range(24);g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in V]
            def key(i,v):return 33+(cy.index(v)-i)%5 if v in cy else 1+sum(1<<k for k in range(5) if v in g[cy[(i+k)%5]])
            rows=[[key(i,v) for v in V] for i in range(5)];cases.append((g,rows))
            start=len(cs)
            for n in (1,2):
                for q in combinations(range(5),n):
                    for s in (False,True):
                        if n==2 and ((q[1]-q[0] in (turn,5-turn))!=s):continue
                        for t in cliques(V,5-n,g,s):cs.append([( -1 if s else 1)*rows[i][v] for i in q for v in V if t>>v&1])
            with Solver(name='cadical195',bootstrap_with=cs[start:]) as single:
                print(turn,via,'route alone',single.solve())
            with Solver(name='cadical195',bootstrap_with=cs) as sl:
                ok=sl.solve();print(turn,via,'cumulative feasible',ok,flush=True)
                if ok:
                    bits={x for x in sl.get_model() if x>0};print('keys',sorted(bits))
                    for G,R in cases:
                        h=[set(r) for r in G]+[set() for _ in range(5)]
                        for i,r in enumerate(R):
                            for v,k in enumerate(r):
                                if k in bits:h[24+i].add(v);h[v].add(24+i)
                            for d in (turn,-turn):h[24+i].add(24+(i+d)%5)
                        assert not any(cliques(range(29),5,h,s) for s in (False,True))
if __name__=='__main__':audit()
