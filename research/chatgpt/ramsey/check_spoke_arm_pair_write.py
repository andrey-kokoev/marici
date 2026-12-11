"""Orders 19 -> 20 -> 21 as ONE local batch: both new vertices meet
one marked arm and its entire first neighborhood in the regular source.
Minimize total additional first contacts, not a lookahead at order 42.
Also test the one-row propagation rule on the state at 20. No ring or
endpoint as input to either construction rule."""
from itertools import combinations,combinations_with_replacement
from random import Random
from pathlib import Path
import json
from check_spoke_arm_cover_write import (seed_end_copy,split_copy,opposite_arm_write,initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,local,pivot,exterior_path,inherited_tip,finish,verify,cliques)

def source_copy(g,S,A,entry):
    vs=sorted(S|{entry});idx={v:i for i,v in enumerate(vs)};h=[{idx[i] for i in g[v] if i in idx} for v in vs];p=pivot(h);assert vs[p]==entry
    path=exterior_path(h,set(range(len(h)))-{p}-h[p]);tip=inherited_tip(h,{idx[v] for v in A});far,=[j for j in path-{tip} if len(h[j]&path)==1];neighbor,=h[far]&path;arm=vs[neighbor];return {arm}|(g[arm]&S)

def write_pair(g,B):
    V=set(range(len(g)));pos=cliques(g,V,3,True);neg=cliques(g,V,4,False);shared=cliques(g,V,3,False);assert cliques(g,B,2,True) # mutual second forced
    rows=[]
    for k in range(len(V-B)+1):
        for q in combinations(sorted(V-B),k):
            r=B|set(q)
            if not any(t<=r for t in pos) and all(t&r for t in neg):rows.append(r)
    pairs=[(x,y) for x,y in combinations_with_replacement(rows,2) if all(t&(x|y) for t in shared)]
    best=min(len(x)+len(y) for x,y in pairs);pair,=[sorted((x,y),key=len) for x,y in pairs if len(x)+len(y)==best];assert len(pair[0])<len(pair[1]);return pair,rows,pairs

def propagate(g,B):
    V=set(range(len(g)));t=cliques(g,V,3,True);q=cliques(g,V,4,False);meet=set(B);miss=set()
    while True:
        n=len(meet)+len(miss)
        for source,opp,clauses in [(meet,miss,t),(miss,meet,q)]:
            for c in clauses:
                gap=c-source;assert gap
                if len(gap)==1:opp.update(gap)
        assert not meet&miss
        if n==len(meet)+len(miss):return meet,V-meet-miss

def build_to_19():
    p,_=two_arm_step(initial_pair());e,c,u=shared_square(p,(0,1));s=spoke_layer(e,c,u);S=set(range(len(s)));A=set(range(len(e)));g=append_rows(s,[entry_row(s,set(range(5)),A,(3,5))[0]]);g=append_rows(g,[writes(g,A)[1]]);g=append_rows(g,[local(g,S,A)[1]]);g=append_rows(g,[split_copy(g,S,A,13,14,15)]);g=append_rows(g,[opposite_arm_write(g,S,A,13)]);g=append_rows(g,[seed_end_copy(g,S,0)]);return g,S,A

def audit():
    g,S,A=build_to_19();B=source_copy(g,S,A,13);(x,y),L,pairs=write_pair(g,B);out=append_rows(g,[x,y]);forced,free=propagate(append_rows(g,[x]),B);assert forced==y and len(free)==1
    perm=list(range(len(g)));Random(211).shuffle(perm);pi=lambda r:{perm[i] for i in r};h=[set() for _ in g]
    for i,r in enumerate(g):h[perm[i]]=pi(r)
    b=source_copy(h,pi(S),pi(A),perm[13]);assert write_pair(h,b)[0]==[pi(x),pi(y)]
    receipt=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(receipt.read_text());assert [sorted(i for i in out[j] if i<j) for j in range(len(out))]==d['first_contacts_per_row'][:21];verify(receipt)
    print('base',sorted(B),'single/pair counts',len(L),len(pairs),'optional at 20',sorted(free));
    for u,v in pairs:
        h=append_rows(g,[u,v]);print('pair extra',sorted(u-B),sorted(v-B),'fits ring',bool(finish(frozenset(d['ordinary_first_distances']),h)))
if __name__=='__main__':audit()
