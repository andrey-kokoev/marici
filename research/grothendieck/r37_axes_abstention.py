"""Post-test diagnostic, not a holdout prediction. Exact recognizability from two-move tables."""
from r37_recognize_axes import *

def shape(L,F):
    n=20;adj={s:{t for t in L if t in F[s]} for s in L};link=any(t>>n for row in F.values() for t in row)
    if link:return 'linked move legal',None
    if any(s in row for s,row in adj.items()):return 'self-compatible',None
    nonempty={s for s in L if adj[s]}
    if not nonempty:return 'no compatible pair',None
    s=min(nonempty);B=adj[s];A=nonempty-B;Z=L-nonempty
    if any(adj[x]!=B for x in A) or any(adj[x]!=A for x in B):return 'not complete bipartite',None
    return ('proper' if Z else 'no zero state'),(A,B,Z)

def site_axes(V,L,parts):
    A,B,_=parts
    return [[v for j,v in enumerate(V) if {s for s in L if s>>j&1}==c] for c in (A,B)]
if __name__=='__main__':
    g=decode(SRC.read_text().splitlines()[3]);c=Counter();ex={}
    for d in combinations(range(22),2):
        V=[i for i in range(22) if i not in d];a=induce(g,V);hit=recognize(a) is not None;L=options(a);F=future(a,L);tag,parts=shape(L,F);assert not hit or tag=='proper';key=(hit,tag)
        if parts and not hit:
            ax=site_axes(V,L,parts);common=[v for j,v in enumerate(V) if all(s>>j&1 for s in L)];key+=((all(ax)),bool(common));ex.setdefault(key,(d,list(map(len,parts)),ax,common))
        c[key]+=1
        if d==(0,9):
            A,B,Z=parts;assert {s for s in L if all(s>>V.index(v)&1 for v in (2,11))}==A and {s for s in L if s>>V.index(16)&1}==B
    print(c);print(ex)
