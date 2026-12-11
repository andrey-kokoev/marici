"""Verify the two final quartets without using either quartet to obtain its premises."""
from check_no_left_reflected_matching import D,F,W,T,data,combinations,pivot,Solver


def run():
    count = 0
    for i,(ns,t) in enumerate(data()):
        if all(t[1,h]==1 for h in (10,11,14)):
            continue
        a = 1 if t[1,D]==1 else W
        b = 0 if t[0,F]==2 else 4
        q1,q2 = (tuple(sorted(q)) for q in ((a,2,D,T),(b,D,F,T)))
        assert set(q1+q2)<=set(ns)
        ids = {e:j for j,e in enumerate(t,1)}
        cs = [[ids[e]*(3-2*v)] for e,v in t.items() if v and e not in (pivot,(D,T),(F,T))]
        for q in combinations(ns,4):
            if q in (q1,q2):continue
            vs = [ids[e] for e in combinations(q,2) if e!=pivot]
            cs.extend((vs,[-v for v in vs]))
        with Solver(name='g4',bootstrap_with=cs) as sat:
            assert sat.solve()
            for e in combinations(q1,2):
                if e!=(D,T):assert not sat.solve(assumptions=[-ids[e]])
            for e in combinations(q2,2):
                if e not in ((D,T),(F,T)):assert t[e]==2
        print(i,q1,q2);count+=1
    assert count==5

if __name__=='__main__':run()
