"""Check the additional possible/required neighbors using six frame length tests."""
from check_no_left_top_signs import data,pivot
from check_no_left_length_toggle import rows
from check_no_left_top_metric_tests import Solver,combinations

# Store (required, optional) extras; W and P,N are implicit.
RULE={
    None: (((),(11,14)),((1,),())),
    (3,4,1): (((14,),()),((),())),
    (10,15): (((14,),()),((15,),())),
    (5,10): (((14,),()),((),())),
    (8,10): (((14,),()),((15,),())),
    (9,10): (((10,14),()),((),(15,))),
    (11,17): (((11,),()),((1,),())),
}

def run():
    for i,((ns,t),(_,sites,_,contacts)) in enumerate(zip(data(),rows(),strict=True)):
        assert sites==ns;test,=list(contacts.intersection(RULE)) or [None];w=16 if 16 in ns else 10
        ids={e:j for j,e in enumerate(t,1)};cs=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot]
        for q in combinations(ns,4):
            vs=[ids[e] for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-v for v in vs]))
        with Solver(name='g4',bootstrap_with=cs) as sat:
            assert sat.solve()
            for sign,base,(required,optional) in zip((1,-1),({w},{0,4}),RULE[test],strict=True):
                must=base|set(required);may=must|set(optional)
                for s in set(ns)-{9,17}:
                    links=[sign*ids[h] for y in (9,17) if (h:=tuple(sorted((s,y))))!=pivot];assert sat.solve(assumptions=links)==(s in may);assert all(not sat.solve(assumptions=[-x]) for x in links)==(s in must)
        print(i,test)

if __name__=='__main__':run()
