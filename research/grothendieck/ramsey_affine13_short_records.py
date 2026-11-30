"""Short orbits under x -> ax+b on F13 with a=1,3,9, by independence number.
Enumerate unions of pair orbits with triangle pruning; never enumerate all graphs.
"""
from collections import Counter
from itertools import combinations
from functools import lru_cache


def fixed_graphs(p,gens):
    unseen=set(combinations(range(p),2));blocks=[]
    while unseen:
        todo=[next(iter(unseen))]; block=set(todo)
        while todo:
            i,j=todo.pop()
            for a,b in gens:
                e=tuple(sorted(((a*i+b)%p,(a*j+b)%p)))
                if e not in block:block.add(e);todo.append(e)
        unseen-=block
        adj=[0]*p
        for i,j in block:adj[i]|=1<<j;adj[j]|=1<<i
        if not any(adj[i]&adj[j] for i,j in block):blocks.append((block,adj))
    blocks.sort(key=lambda pair:-len(pair[0]))
    def visit(k,g):
        if k==len(blocks):
            @lru_cache(None)
            def alpha(m):
                if not m:return 0
                bit=m&-m;i=bit.bit_length()-1
                return max(alpha(m^bit),1+alpha(m&~(bit|g[i])))
            yield alpha((1<<p)-1),g
            return
        yield from visit(k+1,g)
        block,h=blocks[k];new=[x|y for x,y in zip(g,h)]
        if not any(new[i]&new[j] for i,j in block):
            yield from visit(k+1,new)
    yield from visit(0,[0]*p)


def fixed(p,gens):
    return Counter(a for a,_ in fixed_graphs(p,gens))

if __name__=='__main__':
 for p,a in [(7,2),(13,3)]:
    shift=fixed(p,[(1,1)]);rot=fixed(p,[(a,0)]);both=fixed(p,[(1,1),(a,0)])
    print('p alpha fixedShift fixedRot fixedBoth | orbits size 1,3,p')
    for i in range(1,p+1):
        t,r,h=shift[i],rot[i],both[i];assert (t-h)%3==0 and r>=h
        if t+r:print(p,i,t,r,h,'|',h,(t-h)//3,r-h)
