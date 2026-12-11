"""Use the same two-arm attachment selector at each step. 1 = red."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair, two_arm_step as grow


def blue_max(g):
    masks=[0]
    for v,row in enumerate(g):
        red=sum(1<<w for w in row); masks += [m|(1<<v) for m in masks if not m&red]
    return max(m.bit_count() for m in masks)

if __name__=='__main__':
    g=initial_pair()
    for k in range(3,10):
        g,arms=grow(g)
        assert all(not(g[i]&g[j]) for i,j in combinations(range(len(g)),2) if j in g[i])
        print(k,len(g),blue_max(g),[sorted(a) for a in arms])
