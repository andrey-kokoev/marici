"""Finite check of the induced obstructions on six labeled elements.
Generate legal states from empty. Decide two remaining columns jointly.
"""
from collections import Counter
from check_34_capacity_cuts import capacity

def audit():
    hist=Counter()
    def walk(g,ind):
        triples=[s for s in ind if s.bit_count()==3]
        opts=[s for s in ind if all(s&t for t in triples)]
        n=len(g)
        if n<6:
            for s in opts:
                walk([r|((s>>i&1)<<n) for i,r in enumerate(g)]+[s],ind+[t|(1<<n) for t in ind if not t&s])
            return
        pairs=[p for p in ind if p.bit_count()==2]
        # New link red: disjoint neighborhoods; blue: hit each old blue pair jointly.
        extends=any(not(a&b) or all(p&(a|b) for p in pairs) for a in opts for b in opts)
        inherited=capacity(g)[0] is not None
        matching=all(r.bit_count()==1 for r in g)
        assert extends==(not inherited and not matching)
        hist['inherited' if inherited else 'three disjoint red edges' if matching else 'extends']+=1
    walk([], [0]);print(hist)
if __name__=='__main__':audit()
