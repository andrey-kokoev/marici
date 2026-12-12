"""Local capacity certificates for the first cover, using one-site rows and two-site conflicts."""
from itertools import combinations
from check_frontier_diagonal_full_tour import graph,state,up


def run(mark):
    p={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    from check_frontier_second_row_tour import updated
    from frontier_third_contact import third_y_row
    s=up(up(state(p,mark,None)));h=graph(s);g=[set(h[v]) for v in range(17)]
    for row in updated(s,third_y_row):
        for v in row:g[v].add(len(g))
        g.append(set(row))
    cover,=(v for v in range(8,17) if {5,6,7}<=g[v]);V=set(range(20));mask=lambda r:sum(1<<i for i in r)
    E=[mask(e) for e in combinations(V,2) if e[1] in g[e[0]]];T=[mask(t) for t in combinations(V,3) if all(j not in g[i] for i,j in combinations(t,2))]
    blocks=[[[] for _ in V] for _ in range(2)]
    for col,k in [(True,3),(False,4)]:
        for q in combinations(sorted(V),k):
            if all((j in g[i])==col for i,j in combinations(q,2)):blocks[col][q[-1]].append(mask(q[:-1]))
    rs=[]
    def rows(v,r):
        if v==len(V):rs.append(r);return
        if all(t&r!=t for t in blocks[True][v]):rows(v+1,r|1<<v)
        if all(t&r for t in blocks[False][v]):rows(v+1,r)
    rows(0,0)
    ns=[];hits={i for i,r in enumerate(rs) if r>>cover&1};miss=set(range(len(rs)))-hits
    ec=[(e,mask(i for i,r in enumerate(rs) if r&e==e)) for e in E];tc=[(t,mask(i for i,r in enumerate(rs) if not r&t)) for t in T]
    for r in rs:
        y=n=0
        for e,idx in ec:
            if r&e==e:y|=idx
        for t,idx in tc:
            if not r&t:n|=idx
        allowed=((1<<len(rs))-1)^(y&n);adj=set()
        while allowed:
            bit=allowed&-allowed;adj.add(bit.bit_length()-1);allowed-=bit
        ns.append(adj)
    assert all(i not in v for i,v in enumerate(ns))
    def extend(prefix,rest,k):
        if not k:yield prefix;return
        for i in rest:yield from extend(prefix+(i,),{j for j in rest&ns[i] if j>i},k-1)
    triples=list(extend((),miss,3));assert triples and not any(extend((),hits,2)) and not any(extend((),miss,4))
    # Any four compatible rows must have all their pairs in compatible triples.
    edges={e for tri in triples for e in combinations(tri,2)};active=set().union(*map(set,triples));diff={rs[i]^rs[j] for i,j in edges}
    m=mask(mark);assert {rs[i]&m for i in active}=={0,1<<mark[0],1<<mark[1]} and all(d&m for d in diff)
    print(mark,'rows',len(rs),'hits',len(hits),'miss triples',len(triples),'hit pairs and miss quads both zero')

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):run((i,j))
