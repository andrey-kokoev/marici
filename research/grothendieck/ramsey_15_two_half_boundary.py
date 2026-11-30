"""Count the restricted class K in 4379 for n=15, a=6 (not the whole cell).
Fix L={0,1}, R={2,3}, Z={4,5,6}. The common neighbor in Z of each pair
forbids every L-R edge. Independently try all cross-edge choices below.
"""
from itertools import combinations
from math import comb

L, R, Z = (0,1), (2,3), (4,5,6)
def cycles(pair):
    vertices=pair+Z
    for es in combinations(combinations(vertices,2),5):
        if pair not in es and all(sum(v in e for e in es)==2 for v in vertices):
            yield set(es)

def count():
    triangles=[set(combinations(t,2)) for t in combinations(range(7),3)]
    cross=[(i,j) for i in L for j in R]; legal=0
    for left in cycles(L):
        for right in cycles(R):
            if (left ^ right) & set(combinations(Z,2)):continue
            for mask in range(16):
                edges=left|right|{e for k,e in enumerate(cross) if mask>>k&1}
                if any(t<=edges for t in triangles):continue
                # An outside-only negative seven-set would require no edges.
                assert edges and not mask
                legal+=1
    return legal
if __name__=='__main__':
    n=count();total=comb(7,2)*comb(5,2)*n
    assert (n,total)==(12,2520);print(n,'per partition;',total,'restricted fillings')
