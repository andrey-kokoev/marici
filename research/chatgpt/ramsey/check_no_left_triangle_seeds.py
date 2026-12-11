"""Project the shared-seed constraints onto the signs of the top triangle."""
from itertools import product,combinations
from pysat.solvers import Solver
from check_no_left_contact_core import instance,pivot


def run():
    ns,t,cs,groups,var=instance();sides=list(combinations((15,16,17),2));contact=(5,10)
    base=[h for (typ,e),h in groups.items() if typ=='four' or e not in [*sides,contact]]
    pattern=lambda m:''.join('+' if var(e) in m else '-' for e in sides)
    observed=''.join('+' if t[e]==1 else '-' for e in sides);print('Observed triangle:',observed)
    with Solver(name='g4',bootstrap_with=cs) as sat:
        for v,k in product((1,-1),range(5)):
            pats=set();ops=set()
            for a,b in product(range(4),repeat=2):
                h=var(('candidate',k,a,b));fixed=[*base,v*var(contact),h];exclude=[]
                for signs in product((1,-1),repeat=3):
                    if not sat.solve(assumptions=fixed+[s*var(e) for s,e in zip(signs,sides)]):continue
                    m=set(sat.get_model());p=pattern(m);pats.add(p)
                    if p==observed:ops.add((a,b))
                    for q in combinations(ns,4):assert len({var(e) in m for e in combinations(q,2) if e!=pivot})==2
            print(v,'PQRSN'[k],sorted(pats),'observed triangle operations:',sorted(ops),flush=True)

if __name__=='__main__':run()
