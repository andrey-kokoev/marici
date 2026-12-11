"""Check all possible involutive rows on the five seed labels, plus the six-label control."""
from itertools import permutations, product

seed = ((1, 0, 3), (0, 2, 1), (3, 1, 4))
n = 5
rows = [p for p in permutations(range(n)) if all(p[p[y]] == y for y in range(n))]
options = [[p for p in rows if i >= len(seed) or p[:3] == seed[i]] for i in range(n)]
solutions = [t for t in product(*options) if all(t[x][y] == t[y][x] for x in range(n) for y in range(x))]
assert len(solutions) == 1
(table,) = solutions
assert [i for i in range(n) if table[i][i] == i] == [3]
for mod, labels in [(5, (0,1,4,2,3)), (6, (0,1,5,2,3))]:
    def op(x,y): return (1-x-y) % mod
    assert all(op(labels[x],labels[y]) == labels[seed[x][y]] for x in range(3) for y in range(3))
    assert all(op(x,y)==op(y,x) and op(x,op(x,y))==y for x in range(mod) for y in range(mod))
    if mod==5:
        assert all(op(labels[x],labels[y])==labels[table[x][y]] for x in range(n) for y in range(n))
    else:
        assert all(op(x,x)!=x for x in range(mod)) and op(labels[0],labels[4])==4 and op(labels[3],labels[4])==2
print('Unique five-label completion; only b2 self-returns. Six-label self-return-free control verified.')
