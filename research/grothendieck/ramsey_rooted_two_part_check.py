"""Check exact 2-part against witness sizes and independent core gcds (d=2,4).
Run: uv run --with igraph python ramsey_rooted_two_part_check.py"""
from math import comb
from ramsey_flexible_core_divisors import arrow, cores


def two_part(x):
    assert x > 0
    return x & -x


def predicted(n,d):
    assert n >= 2*d and d == two_part(d)
    m=n-1; r=m%(4*d)
    return 1 if r>=d-1 else two_part(m-r)//(2*d)


if __name__=='__main__':
    core=cores(4)
    for d in (2,4,8,16,32,64):
        for n in range(2*d, 34*d):
            m=n-1
            if m%(4*d)<d-1 or m&(2*d):w=comb(m,2*d)*(comb(2*d,d)//2)
            elif m&d:w=comb(m,d)
            else:w=comb(m,d-1)
            p=predicted(n,d)
            assert two_part(w)==p,(n,d,w,p)
            if d in (2,4):assert two_part(arrow(n,d,core)[1])==p
        print(f'd={d}: verified n={2*d}..{34*d-1}')
