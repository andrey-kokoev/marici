"""Host 0, order 22. Run with uv run --with python-sat python check_signature_22.py."""
from collections import Counter, defaultdict
from itertools import combinations
from check_catalogue_bound import cliques
from check_continuation import rows
from search_slot_bound import Parent, host_graph


class Inventory:
    def __init__(self):
        self.p = p = Parent(host_graph(0), 22)
        self.host = dict(zip(p.omitted, p.anchors))
        self.masks = {x: tuple(sum(1 << i for i,t in enumerate(p.triangles[c]) if z & t == t)
                               for c,z in enumerate((~x,x))) for x in sorted(rows(p.g))}
        assert len(self.masks) == 41982
        self.groups = defaultdict(list)
        for x in self.masks:
            key = tuple(sorted(i for i,a in self.host.items() if not self.pair(x,a)))
            self.groups[key].append(x)
        self.repeat = tuple(x for x in self.masks if self.pair(x,x))
        assert self.repeat == tuple(self.groups[()]) == (2349434,2611578,3928221)
        assert all(x in self.groups[i,] for i,x in self.host.items())

    def pair(self, x, y):
        a,b = self.masks[x]
        c,d = self.masks[y]
        return not (a & c and b & d)

    def conflicts(self):
        return [(a,x,y) for a in sorted(self.host) for x,y in combinations(self.groups[a,],2)
                if self.pair(x,y)]


def audit():
    inv = Inventory()
    print('signatures', len(inv.groups), 'rows by size', sorted(Counter(
        len(k) for k,g in inv.groups.items() for x in g).items()))
    conflicts = inv.conflicts()
    print('minimal pairs',len(conflicts))
    print('site, rows, competitive pairs, maximum pairwise count')
    for i in sorted(inv.host):
        xs = inv.groups[i,]
        g = [sum(1 << j for j,y in enumerate(xs) if inv.pair(x,y)) for x in xs]
        k = 1
        while next(cliques(g, (1 << len(xs))-1, k+1),None):
            k += 1
        print(i,len(xs),sum(a == i for a,_,_ in conflicts),k)
    # Minimal three-value Hall violations have union size two and no
    # two members with the same one-site signature.
    counts = Counter()
    for a,b in combinations(sorted(inv.host),2):
        A,B,D = inv.groups[a,], inv.groups[b,], inv.groups.get((a,b),[])
        xs = A+B+D
        g = [sum(1 << j for j,y in enumerate(xs) if inv.pair(x,y)) for x in xs]
        for q in cliques(g,(1 << len(xs))-1,3):
            if sum(i < len(A) for i in q)<=1 and sum(len(A)<=i<len(A)+len(B) for i in q)<=1:
                counts[a,b] += 1
    print('minimal triples',sum(counts.values()),'site pairs',len(counts),counts.most_common(5))


if __name__ == '__main__':
    audit()
