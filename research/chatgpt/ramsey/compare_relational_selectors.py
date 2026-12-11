"""Compare tie sets on the same recorded inputs. No target rows in scoring."""
from itertools import permutations
from ramsey_relational_extensions import next_states
from ramsey_forward_constructor import forward_stages


def symmetries(g,mark):
    vs=tuple(g)
    for p in permutations(vs):
        f=dict(zip(vs,p))
        if any(f[i]!=i for i in mark):continue
        if all({f[j] for j in ns}==g[f[i]] for i,ns in g.items()):yield f


def audit():
    ref=list(forward_stages(3,4,2))[-1];mark=(0,1);bounds=(3,4)
    for n in (5,6,7):
        vs=set(range(n));g={i:ref[i]&vs for i in vs};wanted=ref[n]&vs
        syms=list(symmetries(g,()));marked=list(symmetries(g,mark));scores=[]
        for h,m in next_states(g,mark,n,bounds):
            row=h[n];mob=sum(1 for _ in next_states(h,m,n+1,bounds));k=len(row)
            def keep(fs):return sum({f[v] for v in row}==row for f in fs)
            scores.append((row,(-k,keep(syms),keep(marked),mob,(mob,-k),(mob,-k,keep(marked)))))
        for i in range(6):
            best=max(s[i] for _,s in scores); winners=[r for r,s in scores if s[i]==best];print(n,i,len(winners),wanted in winners)

if __name__=='__main__':audit()
