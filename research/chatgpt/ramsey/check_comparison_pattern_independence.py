"""One label-independent involution on all tagged stages (identity before tag).
It preserves the earlier comparison records on this path and changes the last row."""
from itertools import combinations
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square


def flip(g,m,o):
    a,h=m;out={v:r.copy() for v,r in g.items()}
    if o is not None:
        for v in g[o]-g[a]-{a,h,o}:
            out[h]^={v};out[v]^={h}
    return out


def audit():
    seed,_=two_arm_step(initial_pair())
    for a,r in enumerate(seed):
        for h in r:
            m=a,h;ref,_,_=shared_square(seed,m);o,=[v for v in range(6) if not ref[v]&set(range(6))]
            old=None
            for size in range(5,9):
                g={i:ref[i]&set(range(size)) for i in range(size)};tag=o if o in g else None
                alt=flip(g,m,tag);assert flip(alt,m,tag)==g
                assert all(not all(j in alt[i] for i,j in combinations(q,2)) for q in combinations(alt,3))
                assert all(any(j in alt[i] for i,j in combinations(q,2)) for q in combinations(alt,4))
                if old is not None:assert {i:alt[i]&old.keys() for i in old}==old
                if size<8:assert g==alt
                else:
                    x,=alt[o]-alt[a];assert alt[x]==g[x]|{h} and h not in g[x]
                    assert {i:v-{x} for i,v in alt.items() if i!=x}==old
                old=alt
    print('10 marks: same states through order 7; distinct legal final rows; same marked predecessor')

if __name__=='__main__':audit()
