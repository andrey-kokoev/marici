"""Local [4,5] -> [5,5] entry on the 22-vertex tip-split branch.
Miss an induced source path, meet the entry pentagon outside the source.
No coordinates or target signs in the write. Exhaust the path/pentagon
family separately in the fixed searched ring family for comparison."""
from itertools import combinations as K
from pathlib import Path
from random import Random
import json
from check_spoke_eight_release_22 import build_to_19,source_copy,write_pair,append_rows,write,cliques,finish,verify
from check_spoke_far_end_write import pivot,exterior_path,inherited_tip

def pentagons(g,W):return [set(q) for q in K(sorted(W),5) if all(len(g[i]&set(q))==2 for i in q)]
def phase_entry(g,S,A,entry,tail):
    vs=sorted(S|{entry});idx={u:i for i,u in enumerate(vs)};h=[{idx[u] for u in g[v] if u in idx} for v in vs];p=pivot(h);assert vs[p]==entry
    path=exterior_path(h,set(range(len(vs)))-{p}-h[p]);tip=inherited_tip(h,{idx[i] for i in A});far,=[i for i in path-{tip} if len(h[i]&path)==1];neighbor,=h[far]&path;arm=vs[neighbor]
    bridge,=A&g[tail]&g[arm];start,=(S-A)&g[tail];end,=(S-A)&g[arm]&g[entry];seq=(start,tail,bridge,arm,end);assert len(set(seq))==5 and all((j in g[i])==(b==a+1) for a,i in enumerate(seq) for b,j in enumerate(seq) if b>a)
    ext=set(range(len(g)))-S;cycle,=[q for q in pentagons(g,ext) if entry in q];return (S-set(seq))|cycle,seq,cycle

def add55(g,r):
    V=set(range(len(g)));assert r<=V
    return [ns|({len(g)} if i in r else set()) for i,ns in enumerate(g)]+[set(r)]

def audit():
    g,S,A=build_to_19();pair,_,_=write_pair(g,source_copy(g,S,A,13));g=append_rows(g,pair);r,_=write(g,A);g=append_rows(g,[r]);entry,tail=13,0;v,seq,cycle=phase_entry(g,S,A,entry,tail);out=add55(g,v);V=set(range(len(g)));ext=V-S
    assert not cliques(out,V|{len(g)},5,False) and not cliques(out,V|{len(g)},5,True);assert cliques(g,v,3,True)
    perm=sorted(V);Random(223).shuffle(perm);pi=lambda ns:{perm[i] for i in ns};moved=[set() for _ in perm]
    for i,ns in enumerate(g):moved[perm[i]]=pi(ns)
    assert phase_entry(moved,pi(S),pi(A),perm[entry],perm[tail])[0]==pi(v)
    file=Path(__file__).with_name('spoke_tip_split_42.json');d=json.loads(file.read_text());assert [sorted(i for i in out[j] if i<j) for j in range(len(out))]==d['first_contacts_per_row'][:23];verify(file);print('source path',seq,'pentagon',sorted(cycle),'row',sorted(v),flush=True)
    # S is triangle free, so the degree profile below excludes all graphs
    # except the connected five-vertex path (otherwise triangle plus edge).
    assert not cliques(g,S,3,True);paths=[set(q) for q in K(sorted(S),5) if sorted(len(g[i]&set(q)) for i in q)==[1,1,2,2,2]];cycles=pentagons(g,ext);four=cliques(g,V,4,False);assert not cliques(g,V,4,True);n=0;passing=[]
    for path in paths:
        for C in cycles:
            row=(S-path)|C
            if any(row.isdisjoint(q) for q in four):continue
            n+=1
            if finish(frozenset(d['ordinary_first_distances']),add55(g,row)):passing.append((sorted(path),sorted(C)))
    print('paths',len(paths),'cycles',len(cycles),'legal',n,'admit 42',passing,flush=True)
if __name__=='__main__':audit()
