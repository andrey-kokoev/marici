"""A reversal preserving both ordered line-sum profiles on a legal 17-core.
Standalone verification: no catalogue completeness or solver needed."""
from itertools import combinations
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
s = path.read_text().splitlines()[0]
assert ord(s[0])-63 == 17
bits = ''.join(f'{ord(c)-63:06b}' for c in s[1:])
p = [0,3,5,7,9,10,13,15,2,14,16,12,11,8,6,4,1]
V = range(17)
assert sorted(p) == list(V)
def graph(order):
    return {(i,j) for i,j in combinations(V,2) if bits[max(order[i],order[j])*(max(order[i],order[j])-1)//2 + min(order[i],order[j])]=='1'}
def profile(E):
    return tuple(sum((i,j) in E for j in range(i+1,17)) for i in range(16)), tuple(sum((i,i+d) in E for i in range(17-d)) for d in range(1,17))
G,H = graph(p), graph(p[::-1]); assert profile(G)==profile(H)
for E in G,H:
    assert not any(all(pair in E for pair in combinations(t,2)) for t in combinations(V,3))
    assert not any(all(pair not in E for pair in combinations(t,2)) for t in combinations(V,6))
print('L,R:',profile(G));print('different pair marks:',len(G^H));print('ag in G,H:',(0,6) in G,(0,6) in H)
# Test a partial row with only ar and gr marked +. Does this ALREADY close a forbidden set?
assert ((0,6) in G)!=((0,6) in H)
