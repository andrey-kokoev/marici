"""Test 63 nontrivial cut switches on seven-label Exactly 4 rotation classes.
Each labeled graph is an edge mask. Generate the triangle-free cell, then intersect
it with each orbit under rotations and cut switches. Count rotation classes in it.
"""
from collections import Counter
from itertools import combinations

pairs = list(combinations(range(7), 2))
bit = {e: 1 << j for j, e in enumerate(pairs)}
rotbit = [bit[tuple(sorted(((a+1)%7, (b+1)%7)))] for a,b in pairs]

def rot(m):
    r = 0
    while m:
        b = m & -m; r |= rotbit[b.bit_length()-1]; m ^= b
    return r

def rotations(m):
    out = [m]
    for _ in range(6): out.append(rot(out[-1]))
    return out

def generate(n, mask, ind, out):
    if n == 7:
        if any(s.bit_count()==4 for s in ind): out.add(mask)
        return
    for s in ind:
        ext = [t | 1<<n for t in ind if not s&t]
        if any(t.bit_count()>4 for t in ext): continue
        row = sum(bit[i,n] for i in range(n) if s>>i&1)
        generate(n+1, mask|row, ind+ext, out)

if __name__ == '__main__':
    cell=set(); generate(0,0,[0],cell)
    cuts = [sum(bit[a,b] for a,b in pairs if ((s>>a)^(s>>b))&1) for s in range(64)]
    assert len(set(cuts))==64
    left=cell.copy(); hist=Counter()
    while left:
        m=next(iter(left)); orbit={r^c for r in rotations(m) for c in cuts}; hits=orbit&cell
        assert len(hits)%7==0; hist[len(hits)//7]+=1;left-=hits
    assert sum(k*v for k,v in hist.items())*7==len(cell)==100107
    print('size in rotation classes : number of switch families', sorted(hist.items()))
