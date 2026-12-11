"""24->25. On the marked square keep its four corners and the mate of
the seed head. On the spoke layer meet the common misses of the seed edge.
Split the arm-copy pair and the two phase-entry rows, and take the largest
legal remaining first-contact set if the forced signs permit it. A separate
exhaustive ring projection checks alternatives without providing the row."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_path_exit import build_to_23,local as exit_write,add55,cliques,verify,finish
from check_ring_next_row_domain import next_rows

def local(g,S,A,edge,pairs):
    V=set(range(len(g)));C={i for i in A if len(g[i]&A)==3};U=A-C;tail,head=edge;assert len(C)==len(U)==4 and tail in C and head in U and head in g[tail];mate,=g[head]&U
    on=C|{mate}|((S-A)-g[tail]-g[head]);off=S-on;qs=[cliques(g,V,4,b) for b in (True,False)]
    while True:
        n=len(on)+len(off)
        for yes,no,fours in ((on,off,qs[0]),(off,on,qs[1])):
            for q in fours:
                u=q-yes;assert u
                if len(u)==1:no.update(u)
            for pair in pairs:
                assert len(pair)==2 and not pair<=yes
                if pair&yes:no.update(pair-yes)
        assert on.isdisjoint(off)
        if n==len(on)+len(off):break
    free=V-on-off;r=on|free
    assert all(len(r&q)==1 for q in pairs) and not any(q<=r for q in qs[0]) and all(q&r for q in qs[1]);return r,on,free

def build_to_24():
    g,S,A=build_to_23();prev,*_=exit_write(g,S,A,(0,1),13,14,21,22);return add55(g,prev),S,A

def audit():
    g,S,A=build_to_24();V=set(range(len(g)));pairs=[{19,20},{22,23}];r,on,free=local(g,S,A,(0,1),pairs);out=add55(g,r);receipt=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(receipt.read_text());assert [sorted(i for i in out[j] if i<j) for j in range(len(out))]==d['first_contacts_per_row'][:25];verify(receipt)
    perm=sorted(V);Random(2425).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};h=[set() for _ in perm]
    for i,ns in enumerate(g):h[perm[i]]=pi(ns)
    assert local(h,pi(S),pi(A),(perm[0],perm[1]),[pi(q) for q in pairs])[0]==pi(r)
    fixed=r&S;red=cliques(g,V,4,True);blue=cliques(g,V,4,False);legal=[]
    for k in range(len(V-S)+1):
        for tail in combinations(sorted(V-S),k):
            y=fixed|set(tail)
            if all(q&y for q in blue) and not any(q<=y for q in red):legal.append(y)
    split=[y for y in legal if all(len(y&q)==1 for q in pairs)];print('source',sorted(fixed),'forced on',sorted(on),'free',sorted(free),'total legal',len(legal),'pair-split legal',len(split));assert all(y<=r for y in split)
    D=frozenset(d['ordinary_first_distances']);domain=next_rows(D,g);C={i for i in A if len(g[i]&A)==3};hits=[y for y in domain if C<=y and len(y&A)==5];assert hits==[r];assert finish(D,out);print('all viable next footprints in ring',len(domain),'four corners and any one arm',len(hits),'row',sorted(r))
if __name__=='__main__':audit()
