"""A nine-site partial (3,4) family is infeasible iff it is full."""
from itertools import combinations
from pathlib import Path

src = Path(__file__).resolve().parents[1] / 'chatgpt/ramsey/pauli-realization-catalogues/r34_8.g6'
record = src.read_text().splitlines()[0]
assert ord(record[0])-63 == 8
bits = ''.join(f'{ord(c)-63:06b}' for c in record[1:])
base = {(i,j) for j in range(8) for i in range(j) if bits[j*(j-1)//2+i]=='1'}
for mask, expected in [(7,(0,1)), (15,(1,0))]:
    edges = base | {(i,8) for i in range(8) if mask >> i & 1}
    bad3 = [s for s in combinations(range(9),3) if all(e in edges for e in combinations(s,2))]
    bad4 = [s for s in combinations(range(9),4) if all(e not in edges for e in combinations(s,2))]
    assert (len(bad3),len(bad4)) == expected
    print('extra true neighbors', [i for i in range(8) if mask>>i&1], 'bad triples',bad3,'bad fours',bad4)
