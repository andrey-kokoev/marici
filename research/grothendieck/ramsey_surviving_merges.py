"""Test all support orbits on the distinct shapes that passed the singleton gate."""
from collections import Counter, defaultdict
from ramsey_singleton_destination_gate import collect, graph_code, extend, independent


def report(g):
    I = independent(g)
    n = len(g)
    alpha = max(map(int.bit_count, I))
    orbits = defaultdict(list)
    for s in I:
        parts = [[v for v in range(n) if (s >> v) & 1 == b] for b in (0, 1)]
        key = s.bit_count(), graph_code(g, [p for p in parts if p])
        orbits[key].append(s)
    hist, arrows, two = Counter(), Counter(), Counter()
    for orbit in orbits.values():
        s = orbit[0]
        deleted = [t for t in I if not t & s]
        gain = int(max(map(int.bit_count, deleted)) == alpha)
        k = s.bit_count(), gain, len(I) + len(deleted)
        hist[k] += len(orbit)
        arrows[gain] += len(orbit)
        child = extend(g,s)
        L = independent(child)
        M = [x for x in L if x.bit_count() == alpha + gain]
        for t in L:
            two[gain,int(any(not t & x for x in M))] += len(orbit)
    direct, direct_two = Counter(), Counter()
    for s in I:
        child = extend(g,s)
        L = independent(child)
        a1 = max(map(int.bit_count,L))
        direct[s.bit_count(),a1-alpha,len(L)] += 1
        for t in L:
            a2 = max(map(int.bit_count,independent(extend(child,t))))
            direct_two[a1-alpha,a2-a1] += 1
    assert direct == hist and direct_two == two
    assert sum(two.values()) == sum(k[2]*w for k,w in hist.items())
    return hist, arrows, two, len(orbits)


def main():
    groups,_ = collect()
    for count in (256,260):
        shapes = sorted(groups[count]); assert len(shapes)==2
        profiles = [report(g) for g in shapes]; a,b = (p[0] for p in profiles)
        print('count',count,'orbit counts',[p[3] for p in profiles]); print('source order',[groups[count][g][:2] for g in shapes])
        diff = sorted(k for k in a|b if a[k]!=b[k]); print('first split', (diff[0],a[diff[0]],b[diff[0]]) if diff else None)
        print('all pair destinations',[(k,a[k],b[k]) for k in diff if k[0]==2]);print('arrows',[sorted(p[1].items()) for p in profiles]);print('two arrows',[sorted(p[2].items()) for p in profiles])

if __name__=='__main__':main()
