"""Compare typed forward and reverse comparison records. Sign links only."""
from ramsey_forward_constructor import initial_pair, two_arm_step, shared_square


def read_output(g,m,o):
    a,h=m
    if not g[o]:
        n,=g[h]-{a}; return ('edges',(a,h),(h,n))
    if len(g[o])==1:
        x,=g[o]; b,=g[x]-{o,a};assert a in g[x];return ('ends',a,b)
    x,=g[o]-g[a];prev,=g[o]-{x};b,=g[prev]-{a,o};c,=g[x]-{o}
    assert a in g[prev];return ('line and circle',(a,b),c,m)


def audit():
    seed,_=two_arm_step(initial_pair())
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;n,=seed[h]-{a};b,=seed[n]-{h};c,=seed[a]&seed[b]
            full,_,_=shared_square(seed,m)
            expected=[('edges',(a,h),(h,n)),('ends',a,b),('line and circle',(a,b),c,m)]
            o,=[i for i in range(6) if not full[i]&set(range(6))]
            for size,want in zip((6,7,8),expected):
                V=set(range(size));assert read_output({v:full[v]&V for v in V},m,o)==want
    print('3 comparison records x 10 directed marks recovered')

if __name__=='__main__':audit()
