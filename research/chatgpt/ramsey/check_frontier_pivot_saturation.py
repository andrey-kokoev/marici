"""External feasibility test of filling an edge's last three common-red slots.
The number of slots comes from the [4,5] target and the prefix, not order 24.
"""
from collections import Counter
from itertools import combinations
from check_inherited_frontier_row import frontier_row, prefix
from check_guard_row_pairs import row_masks,masks


def bits(b):
    while b:
        lo=b&-b;b-=lo;yield lo.bit_length()-1


def saturate(g,a,b):
    V=(1<<len(g))-1;common=g[a]&g[b]
    assert b in g[a] and len(common)==1
    rows=[r for r in row_masks(g) if (r>>a)&(r>>b)&1]; m=len(rows)
    banned=[0]*m
    for q in masks(g,3,False):
        ids=[j for j,r in enumerate(rows) if not q&r];col=sum(1<<j for j in ids)
        for j in ids:banned[j]|=col
    assert all(x>>i&1 for i,x in enumerate(banned))
    adj=[((1<<m)-1)^x for x in banned];out=[];tried=0
    blue=masks(g,2,False)
    for i,x in enumerate(adj):
        for j in bits(x>>(i+1)<<(i+1)):
            for k in bits((x&adj[j])>>(j+1)<<(j+1)):
                tried+=1;union=rows[i]|rows[j]|rows[k]
                if any(not q&union for q in blue):continue
                out.append(((rows[i],rows[j],rows[k]),tuple(bits(V^union))))
    print('single rows',m,'pairs',sum(x.bit_count() for x in adj)//2,'pair-compatible triples',tried,'legal triples',len(out))
    return out

if __name__=='__main__':
    g=prefix(17);r,_=frontier_row(g,set(range(5)),set(range(8)),(4,4),(4,5));g.append(r)
    for i in r:g[i].add(19)
    assert g[18]&g[19]=={3}
    counts=Counter()
    for triple,opposite in saturate(g,18,19):
        h=[s.copy() for s in g]
        for row in triple:
            assert row>>17&1
            red=set(bits(row));v=len(h);h.append(red)
            for w in red:h[w].add(v)
        nexts=row_masks(h);counts[opposite,bool(nexts)]+=1
        if nexts:
            print('extendible saturation: common blue',opposite,'next-row count',len(nexts))
    print(counts)
