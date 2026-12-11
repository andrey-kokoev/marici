"""Try to lift the diagonal ring's fourth step across the other branch.
The common eight occupies residues 0 and 1 mod 4. A shift by four is
its first return as a set and moves each corner and spoke on by one.
Enumerate all color-preserving lifts, not just the obvious arm relabeling."""
from check_spoke_reflection_return import maps,runs,C,U
from math import lcm
A=(*C,*U);turn={v:r[(i+1)%4] for r in (C,U) for i,v in enumerate(r)}
def order(f):
    lengths=[];remaining=set(f)
    while remaining:
        x=next(iter(remaining));n=0
        while x in remaining:remaining.remove(x);x=f[x];n+=1
        lengths.append(n)
    return lcm(*lengths)
for n in [8,13,14,16,17]:
    V=set(range(n));g=[r&V for r in runs[0][:n]];fs=maps(g,g,[set(A)]);lifts=[f for f in fs if all(f[v]==turn[v] for v in A)];kernel=[f for f in fs if all(f[v]==v for v in A)]
    print(n,'lifts',len(lifts),'orders',[order(f) for f in lifts],'fix eight pointwise',len(kernel))
    if n==14:print('entry footprint lost',sorted((g[13]&set(A))-{turn[v] for v in g[13]&set(A)}),'gained',sorted({turn[v] for v in g[13]&set(A)}-(g[13]&set(A))))
