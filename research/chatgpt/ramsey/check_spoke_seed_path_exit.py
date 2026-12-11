"""23->24 on the marked spoke path to 42. Form a four-vertex source
path from the seed edge, the preceding entry path and its far exterior arm.
Remove the old entry edge from the later pentagon. Test its two cheapest
repairs. Ring signs enter only in the separate continuation control."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_path_pentagon_entry import (build_to_19,source_copy,write_pair,append_rows,write,phase_entry,add55,pentagons,cliques,finish,verify)


def local(g,S,A,edge,entry,split,closer,last):
    V=set(range(len(g)));tail,head=edge
    # Re-read the marked path which supplied the first [5,5] row. Labels
    # are not used to find its old arm or the third member of this path.
    vs=sorted(V-{last});idx={u:i for i,u in enumerate(vs)};h=[{idx[i] for i in g[v] if i in idx} for v in vs]
    prev,path,cycle=phase_entry(h,{idx[i] for i in S},{idx[i] for i in A},idx[entry],idx[tail]);assert {vs[i] for i in prev}==g[last]
    start,_,_,arm,_=(vs[i] for i in path);cycle={vs[i] for i in cycle}
    # The exterior arm next to the marked arm, on the side away from the tip,
    # is their unique common first neighbor on the eight (start is off it).
    far,=A&g[arm]&g[start];misspath=(head,tail,start,far);assert len(set(misspath))==4 and all((b in g[a])==(j==i+1) for i,a in enumerate(misspath) for j,b in enumerate(misspath) if j>i)
    assert {entry,split}<=cycle and split in g[entry];base=(S-set(misspath))|(cycle-{entry,split})
    fours=cliques(g,V,4,False);needs=[q for q in fours if not q&base];assert needs and not cliques(g,base,4,True)
    repairs=[i for i in set.intersection(*needs)-S if not cliques(g,base|{i},4,True)]
    take,=[i for i in repairs if i in g[closer]];r=base|{take};assert all(q&r for q in fours);return r,misspath,needs,repairs


def build_to_23():
    g,S,A=build_to_19();pair,_,_=write_pair(g,source_copy(g,S,A,13));g=append_rows(g,pair);r,_=write(g,A);g=append_rows(g,[r]);first,_,_=phase_entry(g,S,A,13,0);g=add55(g,first);return g,S,A


def audit(control=True):
    g,S,A=build_to_23();r,path,needs,fix=local(g,S,A,(0,1),13,14,21,22);out=add55(g,r);V=set(range(23));receipt=Path(__file__).with_name('spoke_tip_split_42.json');data=json.loads(receipt.read_text());assert [sorted(i for i in out[j] if i<j) for j in range(24)]==data['first_contacts_per_row'][:24];verify(receipt)
    perm=sorted(V);Random(2324).shuffle(perm);pi=lambda w:{perm[i] for i in w};h=[set() for _ in perm]
    for i,ns in enumerate(g):h[perm[i]]=pi(ns)
    assert local(h,pi(S),pi(A),(perm[0],perm[1]),perm[13],perm[14],perm[21],perm[22])[0]==pi(r)
    print('source path',path,'missed fours',[sorted(q) for q in needs],'one-contact repairs',sorted(fix),'row',sorted(r),flush=True)
    if control:
        tri=cliques(g,V,4,True);blue=cliques(g,V,4,False);D=frozenset(data['ordinary_first_distances']);count=0;admit=[]
        for k in range(len(V-S)+1):
            for t in combinations(sorted(V-S),k):
                y=(S-set(path))|set(t)
                if any(q<=y for q in tri) or not all(y&q for q in blue):continue
                count+=1
                if finish(D,add55(g,y)):admit.append(t)
        print('fixed source / unrestricted tail:',count,'legal; reach 42:',admit,flush=True)
    return out
if __name__=='__main__':audit()
