"""Does intersection of all legal rows define a legal move at 6 -> 7?"""
from collections import Counter
from itertools import combinations
from ramsey_forward_constructor import forward_stages


def audit():
    ref=list(forward_stages(3,4,2))[-1]; V=set(range(6)); g={i:ref[i]&V for i in V}
    def legal(r):
        return (not any(j in g[i] for i,j in combinations(r,2)) and
                not any(all(j not in g[i] for i,j in combinations(t,2)) for t in combinations(V-r,3)))
    rows=[r for mask in range(64) if legal(r:={i for i in V if mask>>i&1})]; least=set.intersection(*rows)
    minimal=[r for r in rows if not any(q<r for q in rows)]
    print(len(rows), Counter(map(len,rows)), 'intersection',least,'legal?',legal(least),'minimal',[sorted(r) for r in minimal]);print('all rows',[sorted(r) for r in rows]);assert ref[6]&V in rows

if __name__=='__main__':audit()
