"""Test the ordered two-mirror action on a midpoint, not a fitted table."""
from fractions import Fraction as F
from itertools import combinations
from check_meet_project_step import foot
from check_pair_mirror_relations import axes, reader, V, setup, Solver


def midpoint(p,q):return tuple(F(x+y,2) for x,y in zip(p,q))
def reflect(p,l):return tuple(2*a-x for a,x in zip(foot(p,l),p))
def d2(p,q):return sum((x-y)**2 for x,y in zip(p,q))


def motor_input(e,origin):
    a,b=sorted(origin[p][1] for p in e)
    assert a and a!=b
    return a,b,midpoint(*e)


def closer(data):
    a,b,m=data
    t=reflect(reflect(m,axes[a]),axes[b]);return d2(t,V[0])<d2(m,V[0])


def audit_cases():
    sites,_,ordered,metric=setup(); origin,*_=reader(V)
    ids={e:k for k,e in enumerate(combinations(sites,2),1)}; pins=ordered|metric
    free=[e for e in ids if e not in pins and all(origin[p][1] for p in e)
          and origin[e[0]][1]!=origin[e[1]][1]]
    clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:
        assert solver.solve(); model=set(solver.get_model());solver.add_clause([-k for k in model]);assert not solver.solve()
    return origin,{e:ids[e] in model for e in free}


if __name__=='__main__':
    origin,truth=audit_cases()
    tests={e:closer(motor_input(e,origin)) for e in truth}
    print('correct',sum(b==truth[e] for e,b in tests.items()),'of',len(tests))
    old_blue=((-3,0),(1,3)); old_red=((-3,1),(1,4));assert not tests[old_blue] and tests[old_red]
    blue=((-1,4),(2,3));red=((0,3),(1,4));assert not truth[blue] and truth[red]
    assert motor_input(blue,origin)==motor_input(red,origin) and blue in tests and red in tests
    print('identical mirrors and midpoint:',motor_input(red,origin))
