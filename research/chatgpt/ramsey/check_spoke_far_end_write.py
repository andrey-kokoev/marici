"""Order 15 -> 16. Local writes take only the marked state, not a 42
witness. One reproduces the previous search row and a shorter rule gives a
new path. Exhaust all single omissions from the spoke source with the two
post-source links second as a separate reachability control."""
from check_spoke_tip_split_write import (initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,pivot,exterior_path,inherited_tip,pentagon_bags,finish,schedule_45,verify)
from random import Random
from pathlib import Path
import json

def local(g,source,earlier):
    # Distinguish the entry pivot from the last write using its regular source.
    post=set(range(len(g)))-source
    p,=[i for i in post if len(g[i]&source)==7];last,=post-{p}
    pre=sorted(source|{p});idx={i:k for k,i in enumerate(pre)};old=[{idx[i] for i in g[j] if i in idx} for j in pre];pc=pivot(old);assert pre[pc]==p
    H=set(range(len(pre)))-{pc}-old[pc];path=exterior_path(old,H);tip=inherited_tip(old,{idx[i] for i in earlier});far,=[i for i in path-{tip} if len(old[i]&path)==1];adj,=old[far]&path
    short=source-{pre[far]}
    # Two adjacent singleton positions in the pivot chart; only one misses
    # the omitted member of the split doubled position.
    bags=pentagon_bags(old,old[pc]);paired=set.union(*(bag for bag in bags if len(bag)==2));omitted,=[i for i in paired if pre[i] not in g[last]];single=set.union(*(bag for bag in bags if len(bag)==1));end,=[i for i in single if old[i]&single and omitted not in old[i]]
    replay=short-{pre[adj],pre[end]};return short,replay

if __name__=='__main__':
    root=Path(__file__).parent;rec=json.loads((root/'spoke_tip_split_42.json').read_text());D=frozenset(rec['ordinary_first_distances']);p,_=two_arm_step(initial_pair());eight,c,u=shared_square(p,(0,1));s=spoke_layer(eight,c,u);S=set(range(len(s)));A=set(range(len(eight)));h=append_rows(s,[entry_row(s,set(range(5)),A,(3,5))[0]]);h=append_rows(h,[writes(h,A)[1]])
    short,replay=local(h,S,A);print('source omissions: short',sorted(S-short),'replay',sorted(S-replay));assert replay==set(rec['first_contacts_per_row'][15]);perm=list(range(len(h)));Random(173).shuffle(perm);pi=lambda r:{perm[i] for i in r};moved=[set() for _ in perm]
    for i,r in enumerate(h):moved[perm[i]]=pi(r)
    assert local(moved,pi(S),pi(A))==(pi(short),pi(replay));ans=[]
    for i in [None,*sorted(S)]:
        new=S if i is None else S-{i};src=append_rows(h,[new]);w=finish(D,src)
        if w:ans.append(i)
        if w and new==short:
            order,g=w;size,seq=schedule_45(g,src);data={'orders':[5,8,13,14,size,42],'ordinary_first_distances':sorted(D),'ring_coordinates_in_write_order':[order[j] for j in seq],'first_contacts_per_row':[[i for i in range(j) if seq[i] in g[seq[j]]] for j in range(42)]};out=root/'spoke_far_end_42.json';out.write_text(json.dumps(data,indent=2)+'\n');verify(out)
    print('successful single omissions',ans);assert ans==[2,3,5,12]
