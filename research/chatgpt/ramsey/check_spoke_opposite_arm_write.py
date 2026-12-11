"""17 -> 18 on the tip-split path. Read the far arm of the old exterior
path. Keep the shared eight except its corner; copy its opposite arm on
the spoke layer. Optional independent controls quantify over every contact
beyond the eight, not only rows which miss the last four births."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_split_copy_write import split_copy
from check_spoke_far_end_write import (initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,local,pivot,exterior_path,inherited_tip,finish,verify)

def opposite_arm_write(g,source,eight,entry):
    pre=sorted(source|{entry});idx={u:i for i,u in enumerate(pre)};old=[{idx[i] for i in g[j] if i in idx} for j in pre];p=pivot(old);assert pre[p]==entry
    path=exterior_path(old,set(range(len(pre)))-{p}-old[p]);tip=inherited_tip(old,{idx[i] for i in eight});other,=[u for u in path-{tip} if len(old[u]&path)==1];far=pre[other];assert far in eight
    corners={i for i in eight if len(g[i]&eight)==3};corner,=g[far]&corners;arm,=g[far]&(eight-corners);assert pre[next(iter(old[other]&path))]==arm
    return (eight-{corner})|(g[arm]&(source-eight))

def audit():
    root=Path(__file__).parent;rec=root/'spoke_tip_split_42.json';data=json.loads(rec.read_text());D=frozenset(data['ordinary_first_distances']);p,_=two_arm_step(initial_pair());e,c,u=shared_square(p,(0,1));s=spoke_layer(e,c,u);S=set(range(len(s)));A=set(range(len(e)))
    g=append_rows(s,[entry_row(s,set(range(5)),A,(3,5))[0]]);g=append_rows(g,[writes(g,A)[1]]);g=append_rows(g,[local(g,S,A)[1]]);g=append_rows(g,[split_copy(g,S,A,13,14,15)]);r=opposite_arm_write(g,S,A,13)
    assert [sorted(i for i in g[j] if i<j) for j in range(17)]+[sorted(r)]==data['first_contacts_per_row'][:18];verify(rec);perm=list(range(len(g)));Random(173).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};moved=[set() for _ in perm]
    for i,ns in enumerate(g):moved[perm[i]]=pi(ns)
    assert opposite_arm_write(moved,pi(S),pi(A),perm[13])==pi(r)
    V=set(range(len(g)));tri=[set(q) for q in combinations(sorted(V),3) if all(j in g[i] for i,j in combinations(q,2))];blue=[set(q) for q in combinations(sorted(V),4) if all(j not in g[i] for i,j in combinations(q,2))];answers=[];nlegal=0
    for cut in [set()]+[{i} for i in sorted(A)]:
        for k in range(len(V-A)+1):
            for t in combinations(sorted(V-A),k):
                row=(A-cut)|set(t)
                if any(q<=row for q in tri) or not all(q&row for q in blue):continue
                nlegal+=1
                if finish(D,append_rows(g,[row])):answers.append((tuple(cut),t))
    print('rule',sorted(r),'legal retaining seven or eight',nlegal,'reaching 42',answers,flush=True);assert answers==[((),(8,10,11)),((6,),(10,11)),((6,),(10,11,12))]
if __name__=='__main__':audit()
