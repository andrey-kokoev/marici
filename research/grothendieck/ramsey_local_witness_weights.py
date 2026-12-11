"""Three future supports are indistinguishable until their named multiplicity is read.
Local incidence assignments: cell (contact mask on processed sites, multiplicity).
When both witnesses contain the new root, its incoming row lives on the same residue.
"""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations,permutations
from math import comb
from ramsey_gain_antichain import independent
from ramsey_transport_overlap import verify

PARENTS=[(48,12,194,194,193,193,60,60),(130,65,176,176,76,76,178,77)]

def weight(g,M,b,D,required,marked):
    n=len(g);full=(1<<n)-1;root=1<<n;a=max(x.bit_count() for x in M);sites=[i for i in range(n) if D>>i&1]+([] if marked else [n]);mass=Counter();orbits=Counter()
    @lru_cache(None)
    def free(dom):
        if not dom:return 1
        v=dom&-dom;return free(dom^v)+free(dom&~(v|g[v.bit_length()-1]))
    @lru_cache(None)
    def hit(dom,needs):
        if not needs:return free(dom)
        x,*rest=needs;rest=tuple(rest);return 0 if not dom&x else hit(dom,rest)-hit(dom&~x,rest)
    I=independent(g);old=[x for x in I if x.bit_count()==b];lift=[x for x in I if x.bit_count()==b-1]
    def visit(i,cells,mult):
        if i<len(sites):
            v=sites[i];bit=1<<v
            for choices in product(*(range(1 if v<n and g[v]&u else k+1) for u,k in cells)):
                out=[];w=mult
                for (u,k),x in zip(cells,choices):
                    if x:out.append((u|bit,x));w*=comb(k,x)
                    if k>x:out.append((u,k-x))
                visit(i+1,out,w)
            return
        def covered(x):return sum(k for u,k in cells if u&x)>=2
        if not all(covered(x) for x in old):return
        dom=full&~required
        for u,_ in cells:
            if u&root:dom&=~u
        needs={x for x in lift if not covered(x|root)}
        count=hit(dom,tuple(sorted(needs|set(M)))) if b==a else hit(dom,tuple(sorted(needs)))-hit(dom,tuple(sorted(needs|set(M))))
        k=sum(k for u,k in cells if u&root)
        if count:mass[k]+=mult*count;orbits[k]+=1
    visit(0,[(0,3)],1);return mass,orbits

def shape(g,M,D):
    blocks=[[i for i in range(len(g)) if x&D&(1<<i)] for x in M];assert len(M)==2 and not(M[0]&M[1])
    # Canonical biadjacency string, side interchange allowed. Side sizes retained.
    return min((len(l),len(r),''.join(str(g[i]>>j&1) for i in l for j in r)) for A,B in [blocks,blocks[::-1]] for l in permutations(A) for r in permutations(B))

def main():
    spectra=[];W={}
    for index,g in enumerate(PARENTS):
        I=independent(g);a=max(x.bit_count() for x in I);M=[x for x in I if x.bit_count()==a];full=(1<<len(g))-1
        if not index:
            for D,expected in [(34,384),(33,0)]:
                ans=weight(g,M,4,D,0,False);assert sum(ans[0].values())==expected;print('local stay test',D,ans)
        spectrum=Counter()
        for x,y in combinations([x for x in I if x.bit_count()==3],2):
            D=full&~(x|y);k=shape(g,M,D);spectrum[k]+=1
            if k not in W:
                # Pull back an actual small graph and its two traces. No removed labels used.
                p,q,bits=k; small=tuple(sum(1<<(p+j) for j in range(q) if bits[i*q+j]=='1') for i in range(p))+tuple(sum(1<<i for i in range(p) if bits[i*q+j]=='1') for j in range(q));traces=((1<<p)-1,((1<<q)-1)<<p)
                W[k]=local_double(small,traces)
        val=sum(v*W[k] for k,v in spectrum.items());assert val==verify(g)[5,2];print('increase double-rooted',len(spectrum),sum(spectrum.values()),val);spectra.append(spectrum)
    for k in sorted(W):
        d=spectra[1][k]-spectra[0][k]
        if d*W[k]:print('shape A B weight delta',k,spectra[0][k],spectra[1][k],W[k],d*W[k])

def local_double(g,traces):
    # Both triples contain root => its support S and the three future supports avoid the union.
    # Sum S on the tiny residue. Use orbit cells, not ordered triples, for future supports.
    I=independent(g);n=len(g);ans=0
    def visit(i,cells,mult):
        nonlocal ans
        if i==n:
            needs=[x for x in traces if sum(k for u,k in cells if u&x)<2]
            ans+=mult*sum(any(not s&x for x in traces) and all(s&x for x in needs) for s in I);return
        for xs in product(*(range(1 if g[i]&u else k+1) for u,k in cells)):
            row=[];w=mult
            for (u,k),x in zip(cells,xs):
                if x:row.append((u|1<<i,x));w*=comb(k,x)
                if x<k:row.append((u,k-x))
            visit(i+1,row,w)
    visit(0,[(0,3)],1);return ans

if __name__=='__main__':main()
