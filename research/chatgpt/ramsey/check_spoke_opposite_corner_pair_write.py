"""25->26. On the eight close-copy the corner opposite the seed tail.
On the new spoke layer take the first contacts of the two opposite corners.
Preserve the older split, require a split on the younger pair, then saturate
the forced signs. The local writer does not search a graph family."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_corner_pair_write import build_to_24,local as previous,add55,cliques,next_rows,verify

def local(g,S,A,tail,older,younger,last):
    V=set(range(len(g)));corners={i for i in A if len(g[i]&A)==3};assert len(corners)==4 and tail in corners;opp,=corners-{tail}-g[tail];source=({opp}|(g[opp]&A))|((S-A)&(g[tail]|g[opp]));on=source|(g[last]&older);off=(S-source)|(older-g[last]);assert len(g[last]&older)==1
    blocks=[cliques(g,V,4,b) for b in (True,False)];waves=[]
    while True:
        must_meet={next(iter(q-off)) for q in blocks[1] if len(q-off)==1}-on;must_miss={next(iter(q-on)) for q in blocks[0] if len(q-on)==1}-off
        if younger&on:must_miss|=younger-on-off
        if younger&off:must_meet|=younger-off-on
        if not (must_meet or must_miss):break
        on|=must_meet;off|=must_miss;assert on.isdisjoint(off);waves.append((sorted(must_meet),sorted(must_miss)))
    assert on|off==V and len(on&younger)==1 and all(not q<=on for q in blocks[0]) and all(q&on for q in blocks[1]);return on,waves

def build_to_25():
    g,S,A=build_to_24();r,_,_=previous(g,S,A,(0,1),[{19,20},{22,23}]);return add55(g,r),S,A

def audit():
    g,S,A=build_to_25();V=set(range(len(g)));r,w=local(g,S,A,0,{19,20},{22,23},24);out=add55(g,r);file=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(file.read_text());assert [sorted(i for i in out[j] if i<j) for j in range(len(out))]==d['first_contacts_per_row'][:26];verify(file)
    perm=sorted(V);Random(2526).shuffle(perm);pi=lambda a:{perm[i] for i in a};m=[set() for _ in perm]
    for i,ns in enumerate(g):m[perm[i]]=pi(ns)
    assert local(m,pi(S),pi(A),perm[0],pi({19,20}),pi({22,23}),perm[24])[0]==pi(r)
    red,blue=(cliques(g,V,4,b) for b in (True,False));legal=[]
    for k in range(len(V-S)+1):
        for t in combinations(sorted(V-S),k):
            x=(r&S)|set(t)
            if all(not q<=x for q in red) and all(q&x for q in blue):legal.append(x)
    pair=[x for x in legal if len(x&{19,20})==len(x&{22,23})==1];assert [x for x in pair if x&{19,20}==g[24]&{19,20}]==[r];domain=next_rows(frozenset(d['ordinary_first_distances']),g);assert [x for x in domain if x&A==r&A]==[r];print('row',sorted(r),'waves',w,'legal for fixed source',len(legal),'with two splits',len(pair),'ring domain size',len(domain))
if __name__=='__main__':audit()
