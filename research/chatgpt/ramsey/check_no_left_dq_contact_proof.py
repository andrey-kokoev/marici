"""Replay the dQ/tR contact proof without any missing top signs assigned."""
from check_no_left_top_signs import data,combinations,pivot
from pysat.solvers import Solver

def run():
    rows=data();ns,t=rows[15];assert ns==rows[1][0] and [(e,b,t[e]) for e,b in rows[1][1].items() if b!=t[e]]==[((11,17),0,1)]
    # Every usable pair other than the listed spokes already has the opposite sign.
    qs=[((1,2,11,17),2,(1,2)),((1,4,9,17),1,(1,9)),((0,2,9,17),1,(2,9)),((0,1,10,16),2,(1,10)),((1,3,9,16),1,(1,9)),((3,9,10,16),1,(9,10)),((4,11,14,16),1,(11,14)),((9,11,16,17),2,None),((9,14,16,17),2,None)]
    short=[];ids={e:i for i,e in enumerate(t,1)}
    for q,b,s in qs:
        spokes={(x,q[-1]) for x in s} if s else {(9,16),(9,17),(q[1],16)}|({(14,17)} if q[1]==14 else set());es=set(combinations(q,2))-{pivot};assert spokes<=es and all(t[e]==3-b for e in es-spokes);short.append([(3-2*b)*ids[e] for e in spokes])
    with Solver(name='g4',bootstrap_with=short) as sat:
        assert sat.solve() and not sat.solve(assumptions=[ids[14,17]])
    for i,(ns,t) in enumerate(rows):
        if [t[1,j] for j in (10,11,14)]!=[1,1,1]:continue
        ids={e:j for j,e in enumerate(t,1)};clauses=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot]
        for q in combinations(ns,4):
            vs=[ids[e] for e in combinations(q,2) if e!=pivot];clauses.extend((vs,[-x for x in vs]))
        with Solver(name='g4',bootstrap_with=clauses) as sat:
            print(i,[(b,c) for b in '+-' for c in '+-' if sat.solve(assumptions=[(1 if b=='+' else -1)*ids[11,17],(1 if c=='+' else -1)*ids[14,17]])]);assert t[9,11]==t[9,14]==1
if __name__=='__main__':run()
