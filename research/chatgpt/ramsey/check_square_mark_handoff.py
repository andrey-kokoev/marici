"""Two [4,5] handoffs. The consuming writer sees no route or stage prefixes."""
from dataclasses import dataclass
from itertools import combinations
from check_square_source_growth import complementing_turn, spoke_layer
from check_flag_square_entry import entry_row, extend_source
from ramsey_forward_constructor import initial_pair, two_arm_step, shared_square


@dataclass(frozen=True)
class Frame:
    corners: tuple
    spokes: tuple

    def layers(self):
        c, u = self.corners, self.spokes
        return {c[0], c[1], c[2], u[0], u[2]}, set(c + u)

    def rename(self, f):
        return Frame(*(tuple(f[i] for i in xs) for xs in (self.corners, self.spokes)))


def fork(seed, edge, diagonal):
    g,c,u = shared_square(seed, edge)
    return (complementing_turn(g,c,u)[0] if diagonal else spoke_layer(g,c,u)), Frame(c,u)


def into45(g, mark, increment):
    bounds = (4-increment[0],5-increment[1])
    _,m,_ = extend_source(g,*mark.layers(),bounds)
    n = 1+max(b for _,b in m)
    assert all(m[i,j]==(j in g[i]) for i,j in combinations(range(len(g)),2))
    for k,bit in ((4,True),(5,False)):
        assert all(any(m[i,j]!=bit for i,j in combinations(q,2)) for q in combinations(range(n),k))
    return n


if __name__=='__main__':
    seed,_ = two_arm_step(initial_pair())
    for diag,inc in ((True,(0,1)),(False,(1,0))):
        g,m = fork(seed,(0,1),diag)
        bounds = (4-inc[0],5-inc[1])
        # Rotate the frame without changing the eight-set. Compare the first write.
        rows = set()
        for k in range(4):
            rotated = Frame(*(xs[k:]+xs[:k] for xs in (m.corners,m.spokes)))
            row,_ = entry_row(g,*rotated.layers(),bounds)
            rows.add(frozenset(row))
        f = list(reversed(range(len(g))))
        renamed = [set() for _ in g]
        for i in range(len(g)): renamed[f[i]] = {f[j] for j in g[i]}
        assert into45(g,m,inc)==into45(renamed,m.rename(f),inc)==24
        print(bounds,'original and reversed labels: legal induced 24; distinct entry rows over rotated frames:',len(rows),flush=True)
