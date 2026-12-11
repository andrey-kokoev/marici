"""What has to change with N/gN if both top pairs are positive at k=4/3?
Default: exact single-copy checks. --distance: closest completions via PySAT.
"""
from itertools import combinations
import sys
from check_no_left_relay import NS,ES,QQ,observations,refute


def edge(a,b):return tuple(sorted((NS.index(a),NS.index(b))))

def index(e):return ES.index(e)+1

pivot=edge('N','gN');contact=edge('dP','tQ');u=edge('Q','tR');v=edge('dQ','tQ')


def problem(extra):
    _,t=observations(QQ(4,3),(0,1,2));assert t[contact]==1 and not any(t[e] for e in (pivot,u,v))
    t=dict(t);t.update({e:1 for e in extra});cs=[]
    for q in combinations(range(len(NS)),4):
        es=list(combinations(q,2))
        for val,s in ((1,1),(2,-1)):
            if not any(t[e]==val for e in es):cs.append(tuple(s*index(e) for e in es if not t[e]))
    return t,cs


def check():
    t,cs=problem([u,v]);p=index(pivot);assert all(not refute(cs+[(z*p,)]) for z in (1,-1))
    coupled={}
    for e in ES:
        if t[e] or e==pivot:continue
        for s in (1,-1):
            if all(refute(cs+[(z*p,),(-s*z*index(e),)]) for z in (1,-1)):coupled[e]=s
    assert coupled=={edge('S','gN'):-1,edge('dN','tQ'):1}
    print('S/gN must oppose N/gN; dN/tQ must match N/gN.')


def distance():
    from pysat.solvers import Solver
    from pysat.card import CardEnc
    t,cs=problem([u,v]);n=len(ES);p=index(pivot)
    shift=lambda x:x+n if x>0 else x-n
    joint=cs+[tuple(shift(x) for x in c) for c in cs]+[(p,),(-shift(p),)];cost=[]
    for e in ES:
        if t[e] or e==pivot:continue
        x=index(e);g=2*n+x;cost.append(g);joint.extend(((-x,shift(x),g),(x,-shift(x),g)))
    for k in (6,7):
        bound=CardEnc.atmost(cost,bound=k,top_id=3*n)
        with Solver(name='g4',bootstrap_with=joint+bound.clauses) as solver:
            assert solver.solve()==(k==7)
            if k==7:
                m=set(solver.get_model());changed=[e for e in ES if e!=pivot and not t[e] and ((index(e) in m)!=(shift(index(e)) in m))];assert len(changed)==7
                print('Closest completions differ on these seven other pairs:',', '.join('/'.join(NS[i] for i in e) for e in changed))

if __name__=='__main__':
    check()
    if '--distance' in sys.argv:distance()
