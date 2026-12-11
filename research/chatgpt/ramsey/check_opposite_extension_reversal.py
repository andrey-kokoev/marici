"""Test opposite ray extensions selected by perpendicular generating hinges."""
from itertools import combinations,product
from collections import Counter
from check_cga_isolated_root import axes,shape,flip,side
from check_mark_length_completion import setup,Solver


def cases(include_fixed=False):
    for i,j in combinations(range(4),2):
        a,b=axes[i],axes[j]
        if a[0]*b[0]+a[1]*b[1]:continue
        for p,q in product(shape,repeat=2):
            if p==q or side(p,a) or side(q,b):continue
            u,v=flip(p,b),flip(q,a)
            fixed=(u==p or v==q)
            if (u in shape and u!=p) or (v in shape and v!=q) or (fixed and not include_fixed):continue
            seed_red=abs(shape.index(p)-shape.index(q)) in (1,4)
            expected=seed_red if fixed else not seed_red
            yield i,j,p,q,u,v,expected

if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)};clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    n=Counter()
    for i,j,p,q,u,v,pred in cases(include_fixed=True):
        e=tuple(sorted((u,v)));truth=ids[e] in model;d2=lambda x,y:sum((a-b)**2 for a,b in zip(x,y));h=d2(p,u)==d2(q,v);n['fixed control' if p==u or q==v else 'both moved',pred==truth,h]+=1
        print(i+1,j+1,p,q,'->',tuple(map(int,u)),tuple(map(int,v)),'pred/actual',pred,truth,'equal radii',h)
    print(n)
