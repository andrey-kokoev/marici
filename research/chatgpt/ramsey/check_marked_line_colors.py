"""Can the old colors factor through incidence with the marked line and hinge?"""
from collections import defaultdict
from itertools import combinations
from check_color_selected_moves import trial, key


def signature(x,y):
    # In this frame pq is y=0, and the fixed hinge is x=0.
    def signs(p): return tuple((a>0)-(a<0) for a in p)
    def relation(a,b):
        if a==b: return 'on' if a==0 else 'parallel'
        return 'cross'
    return (tuple(sorted((signs(x),signs(y)))), tuple(map(relation,x,y)))

for side in (True,False):
    sites,old,_=trial(side)
    groups=defaultdict(dict)
    for x,y in combinations(sites,2):
        groups[signature(x,y)].setdefault(old[key(x,y)], (x,y))
    mixed=[g for g in groups.values() if len(g)==2]
    print('signatures',len(groups),'mixed',len(mixed))
    print('example',mixed[0])
