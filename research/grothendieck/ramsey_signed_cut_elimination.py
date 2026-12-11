"""Select one legal minimal named contact cut from the two limiting blade families.
Signed blade pair (p,n) forbids simultaneously selecting p and omitting n.
Exact Davis-Putnam elimination, not enumeration of cuts or minimal hitting sets.
"""

def absorb(terms):
    keep=[]
    for p,n in sorted(set(terms),key=lambda z:((z[0]|z[1]).bit_count(),z)):
        if p&n: continue
        if not any(a&p==a and b&n==b for a,b in keep):keep.append((p,n))
    return keep


def minimal_cut(order,cliques,independents):
    vertices=(1<<order)-1
    cliques=tuple(cliques);independents=tuple(independents)
    if any(t<0 or t&~vertices for t in cliques+independents):raise ValueError('off-carrier mask')
    terms=absorb([(t,0) for t in cliques]+[(0,t) for t in independents]);stack=[];free=vertices
    while free and terms and (0,0) not in terms:
        # Eliminate a coordinate with fewest opposite-sign pairs first.
        candidates=[1<<i for i in range(order) if free>>i&1]
        v=min(candidates,key=lambda b:sum(bool(p&b) for p,n in terms)*sum(bool(n&b) for p,n in terms))
        left=[(p^v,n) for p,n in terms if p&v]  # residual forbids selecting v
        right=[(p,n^v) for p,n in terms if n&v] # residual forbids omitting v
        neutral=[(p,n) for p,n in terms if not (p|n)&v]
        terms=absorb(neutral+[(p|q,n|m) for p,n in left for q,m in right if not ((p|q)&(n|m))]);stack.append((v,left,right));free^=v
    if (0,0) in terms:return None
    s=0
    def matches(t):return any(p&s==p and not n&s for p,n in t)
    for v,left,right in reversed(stack):
        if matches(right):
            assert not matches(left);s|=v
    # Removing a contact cannot create a clique. Keep it only for a private hit.
    for i in range(order):
        v=1<<i
        if s&v and not any(t&s==v for t in independents):s^=v
    assert all(c&s!=c for c in cliques) and all(t&s for t in independents)
    assert all(any(t&s==v for t in independents) for v in (1<<i for i in range(order)) if s&v)
    return s


if __name__=='__main__':
    # Path a-b-c-d, forbidden triangles and independent triples.
    edges=(3,6,12);nonedges=(5,9,10)
    s=minimal_cut(4,edges,nonedges);assert s==9;print('path: returned contacts',s)
    # Closing the path with a new label produces the cycle; no next cut there.
    edges5=edges+(17,24);nonedges5=nonedges+(18,20)
    assert minimal_cut(5,edges5,nonedges5) is None;print('cycle: empty obstruction derived')
