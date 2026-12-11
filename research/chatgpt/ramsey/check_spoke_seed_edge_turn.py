"""Read the 24 -> 25 source from the last two rows at the seed ends.
No given seed edge, spoke pair, younger split or future copy center."""
import json
from pathlib import Path
from random import Random
from check_spoke_copy_loss_entry import build_to_24, add55, copies, legal, verify


def turn(g,seed,prev,last):
    # These are seed endpoints whose link to the specified row is second.
    def misses(j):
        assert all((v in g[j])==(j in g[v]) for v in seed)
        return frozenset(v for v in seed if j not in g[v])
    a,b=misses(prev),misses(last)
    def edge(p):
        return len(p)==2 and all(p-{v} <= g[v] for v in p)
    if edge(a) and edge(b) and len(a&b)==1:
        return a,b


def select(g,S,A,seed,older,prev,last):
    a,b=turn(g,seed,prev,last)
    head,=b-a
    corners={i for i in A if len(g[i]&A)==3}
    mate,=g[head] & (A-corners)
    spokes={i for i in S-A if not g[i]&b}
    source=corners|{mate}|spokes
    rows=[r for r in legal(g,source,S-source) if len(r&older)==1]
    scored=[(r,len(copies(add55(g,r),S,seed))) for r in rows]
    best=max(n for _,n in scored)
    row,=[r for r,n in scored if n==best]
    return row,source,sorted(n for _,n in scored)


def audit():
    g,S,A=build_to_24(); seed=set(range(5)); older={19,20}
    row,source,scores=select(g,S,A,seed,older,22,23)
    assert turn(g,seed,22,23)==({0,3},{0,1}) and source=={0,2,3,4,6,11,12}
    assert len(scores)==24 and scores[-2:]==[425,427]
    perm=list(range(len(g))); Random(2425).shuffle(perm)
    pi=lambda s:{perm[v] for v in s}; moved=[set() for _ in g]
    for i,s in enumerate(g): moved[perm[i]]=pi(s)
    assert select(moved,pi(S),pi(A),pi(seed),pi(older),perm[22],perm[23])==(pi(row),pi(source),scores)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    rows=json.loads(receipt.read_text())['first_contacts_per_row']
    assert sorted(row)==rows[24]
    h=[]; hits=[]
    for j,r in enumerate(rows):
        h=add55(h,set(r))
        if j>=14 and turn(h,seed,j-1,j): hits.append(j+1)
    assert hits==[24]
    verify(receipt)
    print('turn at orders',hits,'source',sorted(source),'top scores',scores[-2:])

if __name__=='__main__':
    audit()
