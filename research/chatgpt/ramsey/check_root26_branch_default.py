"""Two routes into [4,5]. Retain the incoming growing class as default for
an unresolved final link. Last vertex is 32; supply its own-side row only.
No cross mark of 32 is used to deduce the other cross marks.
"""
from itertools import combinations
from check_window_chain_45 import CHART,hit,legal
from check_diagonal_double_twice import bad_cliques

W=[v for v in range(1,43) if v!=32];H={v for v in W if v!=26 and hit(v,26)}
C=[]
for q in combinations(W,4):
    signs={hit(*e) for e in combinations(q,2)}
    if len(signs)==1:C.append((q,not signs.pop()))
# Initial marks: to the root and to the other members of its second side.
row={v:hit(32,v) for v in W if v not in H};rounds=[]
while True:
    force={}
    for q,need in C:
        if any(row.get(v)==need for v in q):continue
        unknown=[v for v in q if v not in row];assert unknown
        if len(unknown)==1:
            v,=unknown;assert force.setdefault(v,need)==need
    if not force:break
    rounds.append(len(force));row.update(force)
assert set(W)-row.keys()=={33} and all(row[v]==hit(32,v) for v in row)
print('cross marks deduced per round:',rounds)
for source,prefix in [((3,5),CHART),((4,4),CHART[:8]+(4,24,30,33,42))]:
    legal(prefix,*source);assert 32 not in prefix
    first_grew=(source[0]+1,source[1])==(4,5);assert first_grew or (source[0],source[1]+1)==(4,5)
    final={**row,33:first_grew};assert all(any(final[v]==b for v in q) for q,b in C)
    def mark(i,j):return final[j if i==32 else i] if 32 in (i,j) else hit(i,j)
    g=[{j-1 for j in range(1,43) if i!=j and mark(i,j)} for i in range(1,43)]
    assert next(bad_cliques(g,5),None) is None
    print('via',source,'32--33', 'first' if final[33] else 'second', 'verified order 42')
