"""Count support profiles, not colorings. Seven red arms, 19 outside vertices.
Only the support multiset must be invariant under the chosen arm rotation.
No known witness is read. Masks may repeat. Passing is necessary, not sufficient.
"""
from itertools import combinations


def profiles(period, visit=None):
    def rotate(mask):
        low = (1 << period) - 1
        return (mask & ~low) | ((mask << 1) & low) | ((mask >> (period - 1)) & 1)
    unseen = set(range(1, 128))  # empty support and the seven arms form a blue eight
    orbits = []
    while unseen:
        x = min(unseen); orbit = []
        while x in unseen:
            unseen.remove(x); orbit.append(x); x = rotate(x)
        orbits.append(orbit)
    orbits.sort(key=lambda o: (-len(o), -o[0].bit_count()))
    count = 0; example = None
    def rec(start, selected, deg):
        nonlocal count, example
        if len(selected) == 19:
            count += 1
            if visit: visit(selected)
            if example is None: example = selected
            return
        for j in range(start, len(orbits)):
            o = orbits[j]; new = selected + o
            if len(new)>19: continue
            d = [u + sum(x >> i & 1 for x in o) for i,u in enumerate(deg)]
            if max(d)>6 or sum(d)+19-len(new)>42: continue
            # For any labels Y, all vertices inside Y sharing a particular arm
            # form a blue set. They can join every arm outside Y.
            if any(sum(not (x & ~y) and bool(x & (1<<i)) for x in new)>y.bit_count()
                   for y in set(new + [a|b for a,b in combinations(new,2)])
                   for i in range(7) if y & (1<<i)): continue
            rec(j,new,d)
    rec(0,[],[0]*7)
    return count,example

if __name__=='__main__':
    import sys
    for p in map(int,sys.argv[1:] or ['7']): print(p,profiles(p),flush=True)
