"""Print all demands in each upward elimination layer for the displayed 17-core."""
from itertools import combinations
from pathlib import Path

src = Path(__file__).resolve().parents[1] / 'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
g = src.read_text().splitlines()[0]
assert ord(g[0]) - 63 == 17
bits = ''.join(f'{ord(c)-63:06b}' for c in g[1:])
edges = {(1<<i) | (1<<j) for j in range(17) for i in range(j) if bits[j*(j-1)//2+i]=='1'}
rows = {(0,e) for e in edges}
for t in combinations(range(17),5):
    m=sum(1<<i for i in t)
    if all(m&e!=e for e in edges): rows.add((m,0))

def show(layer,rows):
    print(f'Layer {layer}: {len(rows)} demands')
    for p,n in sorted(rows):
        print(' or '.join(chr(97+j)+('+' if p>>j&1 else '-') for j in range(17) if (p|n)>>j&1) or 'FALSE')

show(1,rows)
for i in range(17):
    bit=1<<i
    pos=[(p^bit,n) for p,n in rows if p&bit]
    neg=[(p,n^bit) for p,n in rows if n&bit]
    keep={(p,n) for p,n in rows if not (p|n)&bit}
    keep.update((p|q,n|m) for p,n in pos for q,m in neg if not (p&m or n&q))
    rows=set()
    for p,n in sorted(keep,key=lambda v:(v[0]|v[1]).bit_count()):
        if not any(p&x==x and n&y==y for x,y in rows): rows.add((p,n))
    show(i+2,rows)
assert rows=={(0,0)}
