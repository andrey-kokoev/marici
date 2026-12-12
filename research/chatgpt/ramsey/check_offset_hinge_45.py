"""Fix the offset hinge. Test both initial colors through the catalogue extension."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from check_color_selected_moves import H, audit, key, trial
from check_24_peak_embedding import edge, m

for side in (True, False):
    peak,old,labels=trial(side)
    mids=Counter(tuple(Fraction(a+b,2) for a,b in zip(x,y)) for x,y in combinations(peak,2))
    external={q:n for q,n in mids.items() if q not in peak}
    for q in sorted(q for q,n in external.items() if n==max(external.values())):
        fresh=[H(q,x) for x in peak if H(q,x) not in peak]
        sites=peak+fresh
        assert len(set(sites))==24
        # Multiplication by a nonsquare exchanges the two Paley colors.
        for k in (1,3):
            names={x:m[k*labels[x]%17] for x in peak}
            if all(edge(names[x],names[y])==old[key(x,y)] for x,y in combinations(peak,2)): break
        else: raise AssertionError('old colors do not embed')
        names.update(zip(fresh,sorted(set(range(24))-set(names.values()))))
        colors={key(x,y):edge(names[x],names[y]) for x,y in combinations(sites,2)}
        assert all(colors[k]==v for k,v in old.items())
        audit(sites,colors,4,5)
        print('side',side,'center',tuple(map(str,q)), 'verified [4,5]')
