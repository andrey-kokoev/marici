"""19->20: close-copy the marked arm on the spoke source and distinguish
it from its pivot-facing spoke contact on later rows. Repair the uncovered
old second fours. Local selector uses no ring coordinates or search row."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_end_copy import seed_end_copy
from check_spoke_split_copy_write import split_copy
from check_spoke_opposite_arm_write import opposite_arm_write
from check_spoke_far_end_write import initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows,writes,local,pivot,exterior_path,inherited_tip,finish,verify

def cliques(g,U,k,b):return [set(q) for q in combinations(sorted(U),k) if all((j in g[i])==b for i,j in combinations(q,2))]
def arm_cover_write(g,S,A,entry):
    V=set(range(len(g)));pre=sorted(S|{entry});idx={i:k for k,i in enumerate(pre)};h=[{idx[i] for i in g[j] if i in idx} for j in pre];p=pivot(h);assert pre[p]==entry;path=exterior_path(h,set(range(len(h)))-{p}-h[p]);tip=inherited_tip(h,{idx[i] for i in A});far,=[i for i in path-{tip} if len(h[i]&path)==1];neighbor,=h[far]&path;arm=pre[neighbor];assert arm in A
    contact,=g[arm]&g[entry]&(S-A);base=({arm}|(g[arm]&S))|((V-S)&(g[contact]-g[arm]));assert not cliques(g,base,3,True)
    needs=cliques(g,V-base,4,False);fixes=set.intersection(*needs);chosen,=[i for i in fixes if not cliques(g,base|{i},3,True)];return base|{chosen},base,needs

def audit():
    p,_=two_arm_step(initial_pair());e,c,u=shared_square(p,(0,1));s=spoke_layer(e,c,u);S=set(range(len(s)));A=set(range(len(e)));g=append_rows(s,[entry_row(s,set(range(5)),A,(3,5))[0]]);g=append_rows(g,[writes(g,A)[1]]);g=append_rows(g,[local(g,S,A)[1]]);g=append_rows(g,[split_copy(g,S,A,13,14,15)]);g=append_rows(g,[opposite_arm_write(g,S,A,13)]);g=append_rows(g,[seed_end_copy(g,S,0)])
    r,base,needs=arm_cover_write(g,S,A,13);rec=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(rec.read_text());assert [sorted(i for i in g[j] if i<j) for j in range(len(g))]+[sorted(r)]==d['first_contacts_per_row'][:20];verify(rec);perm=list(range(len(g)));Random(173).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};m=[set() for _ in perm]
    for i,ns in enumerate(g):m[perm[i]]=pi(ns)
    assert arm_cover_write(m,pi(S),pi(A),perm[13])[0]==pi(r)
    V=set(range(len(g)));tri=cliques(g,V,3,True);four=cliques(g,V,4,False);core=r&A;passed=[];count=0
    for k in range(len(V-A)+1):
        for t in combinations(sorted(V-A),k):
            z=core|set(t)
            if any(q<=z for q in tri) or not all(q&z for q in four):continue
            count+=1
            if finish(frozenset(d['ordinary_first_distances']),append_rows(g,[z])):passed.append(z)
    assert passed==[r];print('base',sorted(base),'missed fours',[sorted(q) for q in needs],'write',sorted(r),'legal with fixed eight',count,'reach 42',len(passed))
if __name__=='__main__':audit()
