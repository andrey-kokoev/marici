"""23 -> 24 from the last row at the source and outer ends. No marked
seed edge, entry/split edge, release vertex, or numeric vertex choice."""
import json
from pathlib import Path
from random import Random
from check_spoke_turn_arm_readback import readback
from check_spoke_seed_path_exit import build_to_23,cliques,add55,verify


def select(g,S,A,seed,last):
    # Read last from the old ends, excluding the new vertex itself.
    contact={v for v in range(len(g)) if v!=last and last in g[v]}
    assert contact==g[last]
    P=S-contact; C=contact-S; spokes=S-A
    assert len(P)==5 and len(C)==5 and all(len(g[v]&C)==2 for v in C)
    ends={v for v in P if len(g[v]&P)==1}
    assert len(ends)==2 and ends<=spokes
    start,=[v for v in ends if g[v]&P&seed]
    tail,=g[start]&P; bridge,=(g[tail]&P)-{start}
    near,=(g[bridge]&P)-{tail}; end,=(g[near]&P)-{bridge}
    assert {start,tail,bridge,near,end}==P and end in ends
    head,=(g[tail]&seed)-P; far,=A&g[start]&g[near]
    path=(head,tail,start,far)
    assert all((v in g[u])==(j==i+1) for i,u in enumerate(path) for j,v in enumerate(path) if i<j)
    # Remove the edge between an all-seed and an all-spoke reader.
    a,=[v for v in C if seed<=g[v]]
    b,=[v for v in C & g[a] if spokes<=g[v]]
    base=(S-set(path))|(C-{a,b}); V=set(range(len(g)))
    missing=[q for q in cliques(g,V,4,False) if not q&base]
    assert missing and not cliques(g,base,4,True)
    options={v for v in set.intersection(*missing)-S if not cliques(g,base|{v},4,True)}
    arms={v for v in A if len(g[v]&A)==2}; mate,=arms&g[head]
    take,=options&g[mate]
    return base|{take},path,(a,b),options,mate


def audit():
    g,S,A=build_to_23(); seed=set(range(5))
    r,path,edge,opts,mate=select(g,S,A,seed,22)
    assert path==(1,0,8,5) and edge==(13,14) and opts=={17,20} and mate==4
    assert all(g[i]&set(path)=={1,0,5} for i in opts)
    p=list(range(len(g))); Random(2324).shuffle(p); pi=lambda w:{p[i] for i in w}
    moved=[set() for _ in p]
    for i,w in enumerate(g): moved[p[i]]=pi(w)
    assert select(moved,pi(S),pi(A),pi(seed),p[22])[0]==pi(r)
    h=add55(g,r); q=readback(h,S,A,seed,22,23)[0]
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    rows=json.loads(receipt.read_text())['first_contacts_per_row']
    assert [sorted(r),sorted(q)]==rows[23:25]
    verify(receipt)
    print('new missed path',path,'pentagon edge',edge,'repairs',sorted(opts),'arm',mate)

if __name__=='__main__':
    audit()
