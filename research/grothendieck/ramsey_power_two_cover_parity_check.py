"""Check block remainders, odd witness sizes and least periods (not graph enumeration)."""
from math import comb

for d in (1, 2, 4, 8, 16, 32, 64):
    block = 4*d
    flags = []
    for n in range(2*d, 2*d+2*block):
        m = n-1
        even = 1 <= n % block <= d-1
        flags.append(even)
        assert even == (1 + m % block < d)
        if even:
            assert m >= block
            continue
        if m & (2*d):
            orbit = comb(m, 2*d)*(comb(2*d, d)//2)
        elif m & d:
            orbit = comb(m, d)
        else:
            assert m % block == d-1
            orbit = comb(m, d-1)
        assert orbit % 2 == 1
    if d == 1:
        assert not any(flags)
    else:
        assert next(p for p in range(1,block+1) if flags[:block]==flags[p:p+block]) == block
    print('checked d =', d)
