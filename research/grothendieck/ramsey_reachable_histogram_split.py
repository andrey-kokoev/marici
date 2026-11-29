"""Test the fixed typed overlap histogram on actual reachable (3,4;8) cuts.
For small suffixes count completions by explicit truth-table intersection,
independently of the forward fold. Demand kinds 0/1 require false/true."""
from collections import Counter
from itertools import combinations
from ramsey_global_overlap_fold import count

def bits(x):
 while x:
    b=x&-x;yield b.bit_length()-1;x-=b

def hist(rows):
 typed=[((c,m.bit_count()),m) for c,m in rows];a=Counter(t for t,m in typed)
 b=Counter((min(t,u),max(t,u),(m&v).bit_count()) for (t,m),(u,v) in combinations(typed,2))
 return tuple(sorted(a.items())),tuple(sorted(b.items()))

best=None
def inspect(layer,P,remaining,classes):
 global best
 S=list(bits(remaining&((1<<len(P))-1)));n=len(S)
 if not 1<=n<=7:return layer
 lookup={hs[0]:(c,sum(1<<j for j,i in enumerate(S) if m>>i&1)) for (c,m),hs in classes.items()};full=(1<<(1<<n))-1
 tables={r:sum(1<<x for x in range(1<<n) if (x&r[1] if r[0] else ~x&r[1])) for r in lookup.values()};seen={}
 for state in layer:
    rows=tuple(sorted(lookup[i] for i in bits(state)));h=hist(rows);v=full
    for r in rows:v&=tables[r]
    d=seen.setdefault(h,{})
    for num,old in d.items():
        if num==v.bit_count():continue
        score=(n,len(rows),min(num,v.bit_count())!=0)
        if best is None or score<best[0]:best=(score,[P[i] for i in S],old,num,rows,v.bit_count())
    d[v.bit_count()]=rows
 return layer
if __name__=='__main__':
 print(count(8,3,4,inspect));print(best);assert best
