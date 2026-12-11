"""Exact regular-pentagon flag transports in Q[z]/Phi_5; compare two incidences."""
from fractions import Fraction as F
from itertools import accumulate, combinations


def turn(p):
    a,b,c,d = p
    return (-d,a-d,b-d,c-d)  # z^4 = -1-z-z²-z³


def scale(k,p): return tuple(k*x for x in p)
def add(p,q): return tuple(a+b for a,b in zip(p,q))
def sub(p,q): return add(p,scale(-1,q))


def check(fraction):
    # Translate root to next root, rotate forward, match source landmark to next tip.
    # A direct similarity has no remaining freedom after this flag match.
    u = [(1,0,0,0)]
    for _ in range(4): u.append(turn(u[-1]))
    root = list(accumulate(u, add, initial=(0,0,0,0)))
    assert root[-1] == root[0]
    point = root[1]  # start with the full first edge
    lengths = [1]
    for i in range(3):  # three transports generate four step vectors
        def move(p):
            return add(root[i+1], scale(1/fraction,turn(sub(p,root[i]))))
        landmark = add(root[i],scale(fraction,u[i]))
        assert move(root[i]) == root[i+1] and move(landmark) == root[i+2]
        point = move(point)
        lengths.append(lengths[-1]/fraction)
        assert sub(point,root[i+1]) == scale(lengths[-1],u[i+1])
    return lengths


if __name__ == '__main__':
    same = check(F(1)); mixed = check(F(1,2))
    assert same == [1]*4 and mixed == [1,2,4,8]
    positions = list(accumulate(map(int,mixed),initial=0))
    for m in (17,):
        D = {s*int(a)%m for a in mixed for s in (1,-1)}
        assert all(((positions[j]-positions[i])%m in D)==(j-i in (1,4))
                   for i,j in combinations(range(5),2))
    print('tip -> tip:', list(map(int,same)), 'midpoint -> tip:', list(map(int,mixed)))
