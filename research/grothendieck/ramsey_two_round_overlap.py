"""Frozen (3,7;8) lexicographic test. Round two retains round one, so buckets
already uniform in completion count need no second-round comparison."""
from collections import defaultdict
from itertools import combinations
from ramsey_demand_profile_split import bits, count, completions

report=[]
def branch_counts(free,rows,bit):
 out=[]
 for val in (0,1):
    rest={(c,m&~bit) for c,m in rows if not (m&bit and c==val)}
    out.append(0 if any(not m for c,m in rest) else completions(free^bit,tuple(sorted(rest))))
 assert sum(out)==completions(free,rows)
 return tuple(out)

def inspect(layer,P,remaining,classes,marked=False):
 free=remaining&((1<<len(P))-1);bit=free&-free
 if marked and not bit:return layer
 rows={ids[0]:r for r,ids in classes.items()};ty={i:(c,s.bit_count(),bool(marked and s&bit)) for i,(c,s) in rows.items()};typelist=sorted(set(ty.values()));width=max((t[1] for t in typelist),default=0)+1;tabs={}
 for i,(c,s) in rows.items():
    tab=defaultdict(int)
    for j,(_,t) in rows.items():
        if i!=j:tab[typelist.index(ty[j])*width+(s&t).bit_count()] |= 1<<j
    tabs[i]=tuple(tab.items())
 colors={};groups=defaultdict(list)
 for st in layer:
    ids=tuple(bits(st));col=tuple(colors.setdefault((ty[i],sum((st&m).bit_count()<<(8*z) for z,m in tabs[i])),len(colors)) for i in ids);groups[tuple(sorted(col))].append((ids,col))
 bad1=bad2=0;witness=None;known=False
 for group in groups.values():
    if len(group)<2:continue
    rs=[tuple(sorted(rows[i] for i in ids)) for ids,_ in group]
    nums=[branch_counts(free,r,bit) if marked else completions(free,r) for r in rs]
    if len(set(nums))==1:continue
    bad1+=1;seen={}
    for (ids,col),n in zip(group,nums):
        sig=tuple(sorted((col[a],tuple(sorted((col[b],(rows[i][1]&rows[j][1]).bit_count()) for b,j in enumerate(ids) if a!=b))) for a,i in enumerate(ids)))
        seen.setdefault(sig,{}).setdefault(n,ids)
    for values in seen.values():
        if len(values)>1:
            bad2+=1;witness=[(v,[rows[i] for i in ids]) for v,ids in values.items()]
    if free.bit_count()==8 and {39,41}<=set(nums):known=True
 report.append((free.bit_count(),len(layer),bad1,bad2,known));
 if witness:print('counterexample',witness)
 return layer
if __name__=='__main__':
 import sys
 marked='--marked' in sys.argv
 print(count(8,3,7,lambda *a:inspect(*a,marked=marked)));print('cuts',report);print('states, mixed buckets (rounds 1,2):',[sum(r[i] for r in report) for i in (1,2,3)])
