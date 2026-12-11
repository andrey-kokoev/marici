"""Local construction in N(18). The caller fixes the partial row and asks for a
largest old 18-only side that retains the 3-companion fan. Not a global selector.
"""
from itertools import combinations
from check_live_contact_guard import trial


def edge(g,a,b):return b in g[a]

def verify():
    G,_=trial(17);g=[r&set(range(18)) for r in G[:18]]
    # Inherited from the partial row: its five fixed 18-only contacts; two undecided.
    H={0,2,5,7,8};free={3,4};q=17
    triples=[set(t) for t in combinations(H,3) if all(not edge(g,i,j) for i,j in combinations(t,2))]
    h=min(set.intersection(*triples));path=H-{h}
    ends={x for x in path if len(g[x]&path)==1};interior=path-ends
    assert len(ends)==len(interior)==2
    close={v for v in free if g[v]&path==ends};assert len(close)==1
    u,=close;H.add(u);cycle=H-{h}
    assert all(len(g[i]&cycle)==2 for i in cycle)
    twin,=[x for x in cycle if g[x]&cycle==g[h]&cycle]
    left,right=sorted(g[twin]&cycle)
    v,=(g[left]&cycle)-{twin};w,=(g[right]&cycle)-{twin}
    arms=({left,w},{right,v},{twin})
    local={x:g[x]&(H|{q}) for x in H|{q}}
    def join(a,b):local.setdefault(a,set()).add(b);local.setdefault(b,set()).add(a)
    y=19;join(y,h)
    for a,contacts in enumerate(arms,20):
        for x in {q,y}|contacts:join(a,x)
    for k,red in ((3,True),(5,False)):
        assert all(any((j in local[i])!=red for i,j in combinations(t,2)) for t in combinations(local,k))
    print('reserved old contact',h,'path endpoints',sorted(ends),'closing contact',u,'local arm contacts',arms)

if __name__=='__main__':verify()
