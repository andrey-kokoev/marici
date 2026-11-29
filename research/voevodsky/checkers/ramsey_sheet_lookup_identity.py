"""Trace cell identity in the graph sheet at transcript line 160218. Keys are unordered graph pairs, not colors or cell boundaries. Coordinates are one-based."""
from collections import defaultdict, Counter
from itertools import combinations
from ramsey_sheet_pair_source_control import ANCHORS, red


def lookup_groups():
    groups=defaultdict(list)
    for v in range(1,28):
        for col,a in enumerate(ANCHORS,1):
            if v!=a:
                groups[tuple(sorted((v,a)))].append((v,col))
    return groups

if __name__=='__main__':
    groups=lookup_groups(); multiplicities=Counter(map(len,groups.values()))
    assert multiplicities=={1:152,2:28}
    assert groups[1,5]==[(1,2),(5,1)] and red(1,5)
    assert groups[3,14]==[(3,4)] and groups[12,14]==[(12,4)] and red(3,14) and red(12,14)
    assert all(len(cells)==(2 if all(x in ANCHORS for x in edge) else 1) for edge,cells in groups.items())
    assert len(set(combinations(range(1,28),2))-groups.keys())==171
    print('208 color cells; 180 unordered pairs; 28 duplicate pairs, all anchor-anchor; 171 exterior-exterior pairs absent.')
