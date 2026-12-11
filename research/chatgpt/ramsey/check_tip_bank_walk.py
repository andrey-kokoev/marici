"""Read the marked walk from the tip bank of the generated rim panel."""
from collections import Counter
from itertools import combinations
from check_blank_panel_rows import V, f, squares
from check_synchronized_rims import around, fill

order = around(0,4)  # corner north to own spoke
panel = fill(order,order)
sites = range(17)
def red(i,j):
    i,j = sorted((i,j))
    if i==j: return False
    if j==16: return i<8
    if i//8==j//8: return bool(f(i%8,j%8)) ^ (i>=8)
    return bool(panel[i] & (1<<(j-8)))

def audit(k):
    def link(x,y): return x!=y and red(x,y)==k
    def advance(x,y):
        bank = [v for v in sites if link(y,v)]
        def fork(z):
            via={a for a in bank if a!=z and link(x,a) and
                 any(b!=x and link(a,b) and link(b,z) for b in bank)}
            return any(a!=b for a,b in combinations(via,2))
        z, = (z for z in bank if link(x,z) and fork(z))
        return y,z
    todo={(x,y) for x in sites for y in sites if link(x,y)}
    lengths=Counter()
    while todo:
        start=next(iter(todo));arc=start;path=[]
        while arc in todo:
            todo.remove(arc);path.append(arc[0]);arc=advance(*arc)
        assert arc==start and set(path)==set(sites) and len(path)==len(set(path))
        lengths[len(path)]+=1
    return lengths

if __name__=='__main__':
    for k in (False,True):
        cycles=audit(k)
        assert cycles=={17:8}
        print(k,cycles)
