"""Select the 16->17 write from the marked state. Independently test all
256 writes which keep the previous row's contacts on the marked eight.
The local writer never sees the saved coordinates, signs, or next row."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_far_end_write import (initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,local,pivot,pentagon_bags,finish,verify)

def split_copy(g,source,eight,entry,boundary,previous):
    assert eight<source and set(range(len(g)))-source=={entry,boundary,previous}
    prefix=sorted(source|{entry});idx={v:i for i,v in enumerate(prefix)};before=[{idx[i] for i in g[j] if i in idx} for j in prefix];p=pivot(before);assert prefix[p]==entry
    bags=[{prefix[i] for i in q} for q in pentagon_bags(before,before[p]) if len(q)==2];b,=[q for q in bags if len(q&g[boundary])==1];released,=b-g[boundary]
    return (g[previous]&eight)|(g[released]&(source-eight))

def audit():
    root=Path(__file__).parent;receipt=root/'spoke_tip_split_42.json';data=json.loads(receipt.read_text());p,_=two_arm_step(initial_pair());eight,c,u=shared_square(p,(0,1));spoke=spoke_layer(eight,c,u);A=set(range(len(eight)));S=set(range(len(spoke)));g=append_rows(spoke,[entry_row(spoke,set(range(5)),A,(3,5))[0]]);g=append_rows(g,[writes(g,A)[1]]);g=append_rows(g,[local(g,S,A)[1]]);r=split_copy(g,S,A,13,14,15)
    assert [sorted(j for j in g[i] if j<i) for i in range(16)]+[sorted(r)]==data['first_contacts_per_row'][:17];verify(receipt);perm=list(range(len(g)));Random(173).shuffle(perm);pi=lambda w:{perm[i] for i in w};h=[set() for _ in g]
    for i,ns in enumerate(g):h[perm[i]]=pi(ns)
    assert split_copy(h,pi(S),pi(A),perm[13],perm[14],perm[15])==pi(r)
    D=frozenset(data['ordinary_first_distances']);core=g[15]&A;tail=sorted(set(range(16))-A);tested=legal=0;found=[]
    for k in range(len(tail)+1):
        for t in combinations(tail,k):
            candidate=core|set(t);tested+=1
            try:h=append_rows(g,[candidate])
            except AssertionError:continue
            legal+=1
            if finish(D,h):found.append(candidate)
    assert found==[r];print('tested',tested,'legal',legal,'reach 42',len(found),'next first contacts',sorted(r))
if __name__=='__main__':audit()
