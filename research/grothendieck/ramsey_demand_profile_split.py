"""Test one local histogram per demand at every cut of the labeled 8-site fold.
Count completions independently by Shannon recursion on residual clauses with
unit propagation and memoization. Compare only distinct profiles within a cut."""
from collections import defaultdict
from functools import lru_cache
from ramsey_reachable_histogram_split import bits
from ramsey_global_overlap_fold import count

@lru_cache(None)
def completions(free,rows):
 if not rows:return 1<<free.bit_count()
 c,m=min(rows,key=lambda r:r[1].bit_count());bit=m&-m
 def branch(value):
    new=set()
    for k,s in rows:
        if s&bit and k==value:continue
        s &= ~bit
        if not s:return 0
        new.add((k,s))
    return completions(free^bit,tuple(sorted(new)))
 return branch(c)+(branch(1-c) if m!=bit else 0)

best=None;report=[]
def inspect(layer,P,remaining,classes):
 global best
 free=remaining&((1<<len(P))-1);rows={ids[0]:r for r,ids in classes.items()};tables={};ty={i:(k,m.bit_count()) for i,(k,m) in rows.items()};typelist=sorted(set(ty.values()));maxsize=max((r for _,r in typelist),default=0)+1
 for i,(k,m) in rows.items():
    tab=defaultdict(int)
    for h,(c,n) in rows.items():
        if h!=i:tab[typelist.index(ty[h])*maxsize+(m&n).bit_count()] |= 1<<h
    tables[i]=list(tab.items())
 colors={};seen={};splits=0
 for st in layer:
    keys=[];ids=list(bits(st))
    for i in ids:
        desc=(ty[i],sum((st&group).bit_count()<<(8*t) for t,group in tables[i]));keys.append(colors.setdefault(desc,len(colors)))
    sig=tuple(sorted(keys));old=seen.setdefault(sig,st)
    if old==st:continue
    a=tuple(sorted(rows[i] for i in bits(old)));b=tuple(sorted(rows[i] for i in ids));v=completions(free,a);w=completions(free,b)
    if v!=w:
        splits+=1;score=(free.bit_count(),len(a),min(v,w)!=0)
        if best is None or score<best[0]:best=score,list(bits(free)),a,v,b,w
 report.append((free.bit_count(),len(layer),len(seen),splits));return layer
if __name__=='__main__':
 import sys
 k=int(sys.argv[1]) if len(sys.argv)>1 else 4
 print(count(8,3,k,inspect));print('cuts',report);print('witness',best)
 if k==7:
    _,suffix,a,v,b,w=best
    # Independent truth-table check of the two residual states.
    free=sum(1<<i for i in suffix)
    def brute(rows):
        x=free;num=0
        while True:
            num+=all((x&m if c else ~x&m) for c,m in rows)
            if not x:return num
            x=(x-1)&free
    assert (brute(a),brute(b))==(v,w)
