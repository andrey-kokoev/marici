"""Stress the two sides of the current linear interface independently. Horizon m
asks for at most one missed arm per named test (NOT fixed two hits for m != 3).
"""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import permutations,combinations,product
from math import comb
from ramsey_stay_sandwich_transfer import PARENTS,types,hist
from ramsey_gain_antichain import independent

@lru_cache(None)
def profile(g,Q):
    I=independent(g);miss=Counter(sum(1<<i for i,x in enumerate(Q) if not s&x) for s in I);p=miss.pop(0,0);d={0:1};coeff=[1]
    while d:
        nxt=Counter()
        for u,a in d.items():
            for v,b in miss.items():
                if not u&v:nxt[u|v]+=a*b
        if nxt:coeff.append(sum(nxt.values()))
        d=nxt
    return p,tuple(coeff)

def value(f,m):
    p,c=f;return sum(comb(m,k)*p**(m-k)*b for k,b in enumerate(c[:m+1]))

def main():
    _,a,_=types(PARENTS[0]);_,b,_=types(PARENTS[1]);keys=set(a)|set(b);stats=Counter();bad=[];bins=defaultdict(list);byvalue=defaultdict(list)
    for key in sorted(keys):
        g,Q,_=key;f=profile(g,Q);w=value(f,3);assert w==sum(hist(key).values());bins[f].append(key);byvalue[w].append(f)
        P=permutations(range(len(g)));placements={tuple(sorted(sum(1<<p[i] for i in range(len(g)) if x>>i&1) for x in Q)) for p in P};ws=[value(profile(g,q),3) for q in placements];stats['alignment-sensitive']+=len(set(ws))>1;stats['sign-sensitive']+=min(ws)==0<max(ws);stats['no single perfect but positive']+=not f[0] and w>0
        if min(ws)!=max(ws):bad.append((len(g),key,w,min(ws),max(ws),len(set(ws)),a[key],b[key]));
    print('keys',len(keys),'counts',stats,'all-m profiles',len(bins),'three values',len(byvalue),'same-three split at other m',[(w,len(set(fs))) for w,fs in byvalue.items() if len(set(fs))>1]);print('smallest alignment witness',min(bad));print('largest alignment range',max(bad,key=lambda e:e[4]-e[3]));
    print('max m when no perfect',Counter(len(profile(g,Q)[1])-1 for g,Q,_ in keys if profile(g,Q)[0]==0));print('same all m classes',[(f,len(ks)) for f,ks in bins.items() if len(ks)>1]);
    print('parent weight m=1..7',[[sum(freq*value(profile(g,Q),m) for (g,Q,_),freq in parent.items()) for m in range(1,8)] for parent in (a,b)])

if __name__=='__main__':main()
