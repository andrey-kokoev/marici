"""Fixed local transfer on intact smaller carriers only. After the first arm,
require every further arm to meet every six-set it misses. Seek three tight
unit demands, propagate compulsory hits, and commit a least-mask arm in a
smallest unresolved group (no backtracking). Separately test a 3-colouring of
the remaining pair-compatibility graph as an upper certificate of three arms.
No 27- or 28-label input. Fixed orders: file order, ascending label mask.
"""
from itertools import combinations
from pathlib import Path
from ramsey_three_seven_stem_transfer import inds

def bits(s):
    while s:b=s&-s;yield b.bit_length()-1;s-=b

def decode(s):
    N=[0]*22;assert ord(s[0])==85
    for j in range(22):
        for i in range(j):
            k=j*(j-1)//2+i
            if (ord(s[1+k//6])-63)>>(5-k%6)&1:N[i]|=1<<j;N[j]|=1<<i
    return N

def colour(R,adj):
    cls=[0]*3
    def rec(todo):
        if not todo:return True
        best=-1
        for i in bits(todo):
            avail=[j for j,q in enumerate(cls) if not(adj[i]&q)]
            if not avail:return False
            rank=((3-len(avail))<<16)+(adj[i]&todo).bit_count()
            if rank>best:best=rank;v=i;opts=avail
        for j in opts:
            empty=not cls[j];cls[j]|=1<<v
            if rec(todo^(1<<v)):return True
            cls[j]^=1<<v
            if empty:break
        return False
    ok=rec(R)
    if ok:assert sum(cls)==R and all(not (adj[i]&q) for q in cls for i in bits(q))
    return ok

def positive(i,R,F,T,hit):
    if R.bit_count()<3:return
    # Three demands such that every eligible arm misses at least one. Discard
    # a triple if one miss class is empty. Take first qualifying triple only.
    active=[(t,R&hit[t]) for t in T if t.bit_count()==6 and t&F[i] and R&hit[t]!=R];tri=None
    for (t,h),(u,k) in combinations(active,2):
        common=h&k
        if not common:continue
        for v,l in active:
            if v<=u or common&l:continue
            groups=[k&l,h&l,common]
            if all(groups):tri=(t,u,v);break
        if tri:break
    if not tri:return
    commits=0
    while True:
        changed=False
        for t in T:
            budget=7-t.bit_count()-int(not F[i]&t); hits=hit[t]
            flags=[bool(g&hits) for g in groups];must=flags.count(False)
            if must>budget:return
            if must==budget:
                for j,yes in enumerate(flags):
                    if yes and groups[j]&~hits:groups[j]&=hits;changed=True
        if changed:continue
        amb=[j for j,g in enumerate(groups) if g.bit_count()>1]
        if not amb:break
        j=min(amb,key=lambda j:groups[j].bit_count());groups[j]&=-groups[j];commits+=1
    arms=[F[i]]+[F[g.bit_length()-1] for g in groups];assert all(t.bit_count()+sum(not f&t for f in arms)<=7 for t in T)
    return tri,arms,commits

def main():
    rows=(Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r37_22.g6').read_text().splitlines();assert len(rows)==191
    total=unc=0;wit=None;bad=[];survive=[]
    for n,s in enumerate(rows,1):
        N=decode(s);U=sorted(inds(N,(1<<22)-1));assert max(t.bit_count() for t in U)==6
        F=[t for t in U if all(t&(1<<j|b) for j,b in enumerate(N))];T=[t for t in U if t.bit_count()>=4];six=[t for t in T if t.bit_count()==6];D=[sum(1<<k for k,t in enumerate(six) if not f&t) for f in F];assert all(D)
        adj=[sum(1<<j for j,h in enumerate(D) if not d&h) for d in D];hit=None
        for i,R in enumerate(adj):
            total+=1
            if not colour(R,adj):
                unc+=1;bad.append(n)
                # Four additional arms need four mutually compatible names in R.
                # After picking two, look for any compatible pair in their common link.
                exists=False
                for j in bits(R):
                    later=R&adj[j]&~((2<<j)-1)
                    for h in bits(later):
                        link=later&adj[h]&~((2<<h)-1)
                        if any(link&adj[v] for v in bits(link)):exists=True;break
                    if exists:break
                if exists:survive.append((n,i))
            if wit or R.bit_count()<3:continue
            if hit is None:hit={t:sum(1<<j for j,f in enumerate(F) if f&t) for t in T}
            w=positive(i,R,F,T,hit)
            if w:
                tri,arms,k=w;wit=(n,[list(bits(t)) for t in tri],[list(bits(f)) for f in arms],k);print('witness',wit,flush=True)
    print('anchors',total,'not certified by three colours',unc,'cores',sorted(set(bad)),'remaining after shared-pair test',survive,flush=True)
if __name__=='__main__':main()
