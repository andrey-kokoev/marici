"""Find every binary preimage of each tested two-sided weighted reading, or
stop at a distinct legal mate. Not a census over all possible label orders.
Cells are ordered (start, offset). Row weights are offsets. For columns test
both zero-based and one-based start weights. No need to assume graph is legal
when ruling out any alternative binary preimage. Independent legality check
for every surviving complete assignment."""
from itertools import combinations
from pathlib import Path
from random import Random
from collections import Counter,defaultdict
from functools import lru_cache

N=17;V=range(N);P=list(combinations(V,2));ix={e:k for k,e in enumerate(P)};ALL=(1<<len(P))-1
T=[sum(1<<ix[e] for e in combinations(s,2)) for s in combinations(V,3)]
S=[sum(1<<ix[e] for e in combinations(s,2)) for s in combinations(V,6)]
def legal(g):return not any(t&g==t for t in T) and all(s&g for s in S)
@lru_cache(None)
def table(line,weights):
    choices=[(0,0)]
    for pos,w in zip(line,weights):choices += [(n+w,mask|1<<pos) for n,mask in choices]
    groups=defaultdict(list)
    for n,mask in choices:groups[n].append(mask)
    return groups

def rules(base):
    rows=[(tuple(ix[i,j] for j in range(i+1,N)),tuple(range(1,N-i))) for i in range(N-1)]
    cols=[(tuple(ix[i,i+d] for i in range(N-d)),tuple(range(base,base+N-d))) for d in range(1,N)]
    return [(l,w,table(l,w),sum(1<<e for e in l)) for l,w in rows+cols]

def reading(g,R):return tuple(sum(w for e,w in zip(line,ws) if g>>e&1) for line,ws,_,_ in R)

def preimages(g,R,legal_only=False):
    targets=reading(g,R);bins=[(l,groups[t]) for (_,_,groups,l),t in zip(R,targets)]
    def visit(on,off):
        while True:
            old=(on,off);best=None
            for line,ms in bins:
                if not(line&~(on|off)): # still check the fully fixed line
                    if (line&on) not in ms:return
                    continue
                req=line&on;ban=line&off;poss=[m for m in ms if m&req==req and not m&ban]
                if not poss:return
                union=0;inter=line
                for m in poss:union|=m;inter&=m
                on|=inter;off|=line^union
                if len(poss)>1 and (best is None or len(poss)<len(best[1])):best=(line,poss)
            if legal_only and (any(t&on==t for t in T) or any(s&off==s for s in S)):return
            if (on,off)==old:break
        if (on|off)==ALL:
            assert reading(on,R)==targets;yield on;return
        line,ms=best
        for m in ms:yield from visit(on|m,off|(line^m))
    yield from visit(0,0)

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--orders',type=int,default=20);ap.add_argument('--base',type=int,choices=(0,1));args=ap.parse_args()
 src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6';records=src.read_text().splitlines()
 for base in ([args.base] if args.base is not None else [1,0]):
    R=rules(base);counts=Counter();rng=Random(4362);example=None
    for idx,s in enumerate(records,1):
        b=''.join(f'{ord(c)-63:06b}' for c in s[1:]);E={(i,j) for i,j in P if b[j*(j-1)//2+i]=='1'}
        for trial in range(args.orders):
            p=list(V)
            if trial:rng.shuffle(p)
            g=sum(1<<ix[i,j] for i,j in P if tuple(sorted((p[i],p[j]))) in E);assert legal(g)
            alts=0;found=False
            for h in preimages(g,R,legal_only=(base==0)):
                if h==g:found=True;continue
                alts+=1
                if example is None:example=(idx,trial,tuple(p),[(i,j) for i,j in P if ((h^g)>>ix[i,j])&1])
                if legal(h):print('LEGAL COLLISION',base,idx,p,hex(g),hex(h),flush=True);raise SystemExit
            assert found;counts[alts]+=1
    print('start base',base,'all binary preimages' if base else 'legal preimages only','orders by number of alternatives',sorted(counts.items()),'first binary collision',example,flush=True)
