"""External upper bound for continuations of the actual pressure-row prefix."""
from itertools import combinations
from check_guard_prefix_loss import pressure_row, trial, cliques, bad


def masks(g,k,red):return [sum(1<<i for i in q) for q in cliques(g,k,red)]

def row_masks(g):
    tests=[[] for _ in g]
    for k,red in ((3,True),(4,False)):
        for q in masks(g,k,red):tests[q.bit_length()-1].append((q,red))
    def visit(i,s):
        if i==len(g):yield s;return
        for t in (s,s|1<<i):
            if all((t&q!=q if red else bool(t&q)) for q,red in tests[i]):yield from visit(i+1,t)
    return list(visit(0,0))


def pair_test(g):
    rows=row_masks(g); edges=masks(g,2,True); triples=masks(g,3,False)
    def forced(a,b):
        return (any(a&b&q==q for q in edges),any((a|b)&q==0 for q in triples))
    adj=[set() for _ in rows];dup=[]
    for i,a in enumerate(rows):
        if not all(forced(a,a)):dup.append(i)
        for j in range(i):
            if not all(forced(a,rows[j])):adj[i].add(j);adj[j].add(i)
    # Color compatibility graph: at most one future vertex per color if duplicates clash.
    colors=[]
    for i in sorted(range(len(rows)),key=lambda i:-len(adj[i])):
        group=next((group for group in colors if group.isdisjoint(adj[i])),None)
        if group is None:colors.append({i})
        else:group.add(i)
    print('order',len(g),'rows',len(rows),'repeatable rows',len(dup),'compatible pairs',sum(map(len,adj))//2,'color sizes',list(map(len,colors)))
    assert set.union(*colors)==set(range(len(rows)))
    assert all(not (adj[i] & group) for group in colors for i in group)
    return rows,adj,dup,colors

def blue_tail_capacity():
    full,_=trial(17); base=19; g=[r&set(range(base)) for r in full[:base]]
    rs=row_masks(g); assert len(rs)==2730 and 18 in g[17]
    assert all(r&(3<<17)==3<<17 for r in rs)  # every future pair must be blue
    M=(1<<len(rs))-1; blocked=[0]*len(rs)
    for q in masks(g,3,False):
        ids=[i for i,r in enumerate(rs) if not r&q]; s=sum(1<<i for i in ids)
        for i in ids:blocked[i]|=s
    assert all(b>>i&1 for i,b in enumerate(blocked))
    adj=[M^b for b in blocked]; blue={k:masks(g,k,False) for k in (1,2)}
    def walk(xs,c):
        best=len(xs)
        if best==4:return best
        while c:
            bit=c&-c;c^=bit;i=bit.bit_length()-1; ys=xs+[i]
            if any(all(not rs[j]&q for j in t) for k in (3,4) for t in combinations(ys,k) for q in blue[5-k]):continue
            best=max(best,walk(ys,c&adj[i]))
        return best
    return base+walk([],M)

if __name__=='__main__':
    g,_=trial(13); _,_,dup,colors=pair_test(g)
    assert len(g)==17 and not dup and len(colors)==3
    s=pressure_row(g,13,True);v=len(g);g.append(s)
    for x in s:g[x].add(v)
    rows,adj,dup,colors=pair_test(g)
    assert not dup and len(colors)==2
    # Verify the lower bound with one actual compatible pair, keeping all old links.
    i,j=next((i,min(ns)) for i,ns in enumerate(adj) if ns)
    base=len(g)
    for row in (rows[i],rows[j]):
        s={x for x in range(base) if row>>x&1};v=len(g);g.append(s)
        for x in s:g[x].add(v)
    if any((rows[i]|rows[j])&q==0 for q in masks(g[:base],3,False)):
        g[base].add(base+1);g[base+1].add(base)
    assert len(g)==20 and bad(g,base) is None
    print('exact reachable order for both fixed prefixes: 20')
    assert blue_tail_capacity()==22
    print('exact reachable order for the 19-prefix on the other branch: 22')
