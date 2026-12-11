"""24 -> 25. Read both ends of the seed turn. Reverse the last contact
at earlier outer vertices that meet either end's arm. Take the greatest
legal completion under inclusion. No marked old pair or successor counts."""
import json
from pathlib import Path
from random import Random
from check_spoke_seed_edge_turn import turn,build_to_24,add55,legal,verify
from check_spoke_seed_path_exit import build_to_23,local as exit_row


def readback(g,S,A,seed,prev,last):
    a,b=turn(g,seed,prev,last)
    old,=a-b; new,=b-a
    corners={i for i in A if len(g[i]&A)==3}; arms=A-corners
    left,=arms & g[old]; right,=arms & g[new]
    outer=set(range(len(g)))-S-{prev,last}
    readers=outer & (g[left]|g[right])
    table={i:(prev in g[i],last in g[i]) for i in readers}
    source=corners|{right}|{i for i in S-A if not g[i]&b}
    on=source|{i for i in readers if not table[i][1]}
    off=(S-source)|(readers-on)
    rows=list(legal(g,on,off)); assert rows
    row=set.union(*rows); assert row in rows
    return row,rows,(left,right),table


def audit():
    g,S,A=build_to_24(); seed=set(range(5)); prev,last=22,23
    r,ls,arms,t=readback(g,S,A,seed,prev,last)
    assert arms==(7,4) and {r0 for r0,(a,b) in t.items() if a==b and r0 in g[7]}=={19,20}
    assert {r0 for r0,(a,b) in t.items() if a==b and r0 in g[4]}=={15,16}
    assert {frozenset(r-s) for s in ls}=={frozenset(),frozenset({21}),frozenset({23})}
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert sorted(r)==json.loads(receipt.read_text())['first_contacts_per_row'][24]
    p=list(range(len(g))); Random(724).shuffle(p); pi=lambda x:{p[i] for i in x}
    h=[set() for _ in p]
    for i,x in enumerate(g): h[p[i]]=pi(x)
    assert readback(h,pi(S),pi(A),pi(seed),p[prev],p[last])[0]==pi(r)
    f,S,A=build_to_23(); x,_,_,fix=exit_row(f,S,A,(0,1),13,14,21,22)
    other,=set(fix)-x; h=add55(f,(x-set(fix))|{other})
    q,ls2,_,t2=readback(h,S,A,seed,prev,last)
    assert q^r=={17,20} and len(ls2)==6
    assert {i for i,(a,b) in t2.items() if a==b and i in h[7]}=={17,19}
    verify(receipt)
    print('arms',arms,'readers',sorted(t),'legal completions',len(ls),'alternative',len(ls2))

if __name__=='__main__':
    audit()
