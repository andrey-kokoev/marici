"""Push a marked I-S-I term one step without building child graphs.
Z is the bitset of allowed third supports; x,y and all three pair signs stay fixed.
Sum over a fourth support w on the old graph and its three new-slot signs.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import subprocess, tempfile, os
from ramsey_star_center_delta import families,PARENTS
from ramsey_singleton_destination_gate import graph_code, independent, extend


def update(g):
    I=independent(g); a=max(map(int.bit_count,I)); full=(1<<len(I))-1
    avoid={w:sum(1<<i for i,t in enumerate(I) if not t&w) for w in I}
    @lru_cache(None)
    def witness(size,u):
        v=0
        for m in I:
            if m.bit_count()==size and not m&u:v|=avoid[m]
        return v
    orbits={}
    for x in I:
        if not witness(a,x):continue
        p=[[v for v in range(len(g)) if ((x>>v)&1)==i] for i in (0,1)]
        orbits.setdefault((x.bit_count(),graph_code(g,[z for z in p if z])),[]).append(x)
    counts=Counter(); collision=None
    for orbit in orbits.values():
        x=orbit[0];mult=len(orbit)
        for iy,y in enumerate(I):
            for h in (0,1):
                if (h and x&y) or (not h and witness(a,x)>>iy&1):continue
                for b,c in ((0,0),(1,0),(0,1),(1,1)):
                    if h and b and c:continue
                    top=(0 if b else witness(a,x))|(0 if c else witness(a,y))
                    near=0 if h or b or c else witness(a-1,x|y)
                    legal=(avoid[x] if b else full)&(avoid[y] if c else full)
                    for kind,Z in [('top',legal&top),('near',legal&near&~top)]:
                        if not Z:continue
                        counts[kind,'terms']+=1
                        n=Z.bit_count();tot=inc=0
                        for w in I:
                            # Bit flags i,j attach the fourth label to slots 1,2.
                            okx=not w&x; oky=not w&y
                            tot+=n*(1+okx+oky+(okx and oky and not h))
                            # With an edge to slot 3 the move cannot gain.
                            px=okx and not b;py=oky and not c
                            tot+=(Z&avoid[w]).bit_count()*(1+px+py+(px and py and not h))
                            X=0 if b else witness(a,x|w);Y=0 if c else witness(a,y|w)
                            N=0 if not near else witness(a-1,x|y|w)
                            inc+=(Z&(X|Y|N)).bit_count()
                            if okx:inc+=(Z&Y).bit_count()
                            if oky:inc+=(Z&X).bit_count()
                        counts[kind,'pieces']+=mult*n;counts[kind,'stay']+=mult*(tot-inc);counts[kind,'gain']+=mult*inc
                        if collision is None and n>=2:
                            seen={}
                            for iz,z in enumerate(I):
                                if not Z>>iz&1:continue
                                l=len(g);child=extend(extend(extend(g,x),y|(h<<l)),z|(b<<l)|(c<<(l+1)));K=independent(child);M=[m for m in K if m.bit_count()==a+2];d=sum(any(not s&m for m in M) for s in K)
                                if len(K) in seen and seen[len(K)][1]!=d:
                                    collision=(x,y,h,b,c,kind,len(K),seen[len(K)],(z,d));break
                                seen[len(K)]=(z,d)
    return counts,collision

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/('check.exe' if os.name=='nt' else 'check');subprocess.run(['rustc','-O',Path(__file__).with_name('ramsey_isis_reference.rs'),'-o',exe],check=True)
        for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
            for arms in ((2,k,2|k),(0,2|k,2|k)):
                h,I,_,_=families(g,s,arms);counts,collision=update(h);total=tuple(sum(counts[p,j] for p in ('top','near')) for j in ('pieces','stay','gain'));ref=tuple(map(int,subprocess.check_output([exe],input=' '.join(map(str,h)),text=True).split()));assert ref==total
                print(name,len(I),total,dict(counts),'same term & child count collision',collision,flush=True)
