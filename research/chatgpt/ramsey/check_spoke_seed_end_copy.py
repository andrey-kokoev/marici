"""18 -> 19 on the original tip-split path. Closed copy of the marked
seed-edge tail inside the regular source, opposite signs outside it. No ring
coordinates or order-42 graph in the local write. Search only for controls."""
from itertools import combinations
from random import Random
from pathlib import Path
import json
from check_spoke_split_copy_write import split_copy
from check_spoke_opposite_arm_write import opposite_arm_write
from check_spoke_far_end_write import initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,local,finish,verify

def seed_end_copy(g,source,tail):
    assert tail in source
    return {tail}|(g[tail]&source)|((set(range(len(g)))-source)-g[tail])

def audit():
    p,_=two_arm_step(initial_pair());edge=(0,1);eight,c,u=shared_square(p,edge);spoke=spoke_layer(eight,c,u);S=set(range(len(spoke)));A=set(range(len(eight)));g=append_rows(spoke,[entry_row(spoke,set(range(5)),A,(3,5))[0]]);g=append_rows(g,[writes(g,A)[1]]);g=append_rows(g,[local(g,S,A)[1]]);g=append_rows(g,[split_copy(g,S,A,13,14,15)]);g=append_rows(g,[opposite_arm_write(g,S,A,13)])
    V=set(range(len(g)));P=V-S;r=seed_end_copy(g,S,edge[0]);assert [i for i in S if g[i]&P=={min(P),max(P)}]==[edge[0]]
    perm=list(range(len(g)));Random(181).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};moved=[set() for _ in perm]
    for i,ns in enumerate(g):moved[perm[i]]=pi(ns)
    assert seed_end_copy(moved,pi(S),perm[edge[0]])==pi(r)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json');data=json.loads(receipt.read_text());assert [sorted(i for i in g[j] if i<j) for j in range(len(g))]+[sorted(r)]==data['first_contacts_per_row'][:19];verify(receipt);D=frozenset(data['ordinary_first_distances'])
    def check(rows):
        legal=[];reaches=[]
        for key,row in rows:
            try:h=append_rows(g,[row])
            except AssertionError:continue
            legal.append(key)
            if finish(D,h):reaches.append(key)
        return legal,reaches
    L,W=check((i,seed_end_copy(g,S,i)) for i in sorted(S));print('source anchor: legal',L,'reach 42',W);assert W==[edge[0]]
    L,W=check((t,(r&S)|set(t)) for k in range(len(P)+1) for t in combinations(sorted(P),k));print('post-source choices: legal',L,'reach 42',W);assert W==[(14,15,16)]
if __name__=='__main__':audit()
