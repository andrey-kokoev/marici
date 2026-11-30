"""Find a named no-extension certificate by partial line propagation, without
branching or input of individual pair verdicts. Fixed one-based L,R from
ramsey_r36_weighted_side_preimages. Host is assumed legal. Stop the instant
current marks prove five saturated mutually negative sites, or at fixed point."""
from itertools import combinations
from pathlib import Path
from ramsey_r36_weighted_side_preimages import rules,reading,legal,P,ix,V,ALL,S
bit=lambda i,j:1<<ix[tuple(sorted((i,j)))]
incident=[sum(bit(i,j) for j in V if i!=j) for i in V]

def decode(R,targets):
 on=off=0;bins=[(line,groups[t]) for (_,_,groups,line),t in zip(R,targets)]
 def certificate():
    sat=[i for i,v in enumerate(incident) if (v&on).bit_count()==5]
    for c in combinations(sat,5):
        if all(off&bit(i,j) for i,j in combinations(c,2)):return c
 def report(c):return c,(ALL^(on|off)).bit_count(),[[j for j in V if j!=i and on&bit(i,j)] for i in c] if c else []
 while True:
    old=(on,off)
    for line,choices in bins:
        compatible=[s for s in choices if s&(on&line)==on&line and not s&off];assert compatible
        every=line;some=0
        for m in compatible:every&=m;some|=m
        on|=every;off|=line^some
        c=certificate()
        if c:return report(c)
    for i,line in enumerate(incident):
        neigh=[j for j in V if j!=i and on&bit(i,j)]
        for a,b in combinations(neigh,2):off|=bit(a,b)
        if len(neigh)==5:off|=line&~on
        if i==0: # once per sweep: a six-set with one possible plus forces it
            for v in S:
                rem=v&~off
                assert rem
                if rem.bit_count()==1:on|=rem
        assert not on&off
        c=certificate()
        if c:return report(c)
    if old==(on,off):return report(None)

if __name__=='__main__':
 R=rules(1);src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
 for k,s in enumerate(src.read_text().splitlines(),1):
    b=''.join(f'{ord(c)-63:06b}' for c in s[1:]);g=sum(bit(i,j) for i,j in P if b[j*(j-1)//2+i]=='1');assert legal(g);c,n,ns=decode(R,reading(g,R));print(k,c,n,ns,flush=True)
    if c:assert all(not g&bit(i,j) for i,j in combinations(c,2)) and all(sum(bit(i,j) for j in a)==g&incident[i] for i,a in zip(c,ns))
