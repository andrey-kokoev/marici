"""Isolate the first obstruction using all four rows, with the largest B
core first. Count unordered row multisets per fixed unlabeled core."""
from itertools import combinations,combinations_with_replacement
from ramsey_typed_overlap_growth import key,extensions

def audit(g,on_failure=None):
 n=len(g);V=range(n);rows=[m for m in range(1<<n) if all(not (g[i]&m) for i in V if m>>i&1)];ind={k:[m for m in rows if m.bit_count()==k] for k in [2,3]};p={(s,t) for s in rows for t in rows if all(x&(s|t) for x in ind[3])};q={s|t|u for s,t,u in combinations_with_replacement(rows,3) if all(x&(s|t|u) for x in ind[2])};survive=fail=0;example=None
 for r in combinations_with_replacement(rows,4):
    if not all((s,t) in p for s,t in combinations(r,2)) or not all(s|t|u in q for s,t,u in combinations(r,3)):continue
    survive+=1;U=r[0]|r[1]|r[2]|r[3]
    if U==(1<<n)-1:continue
    fail+=1
    if on_failure is not None:on_failure(g,r,((1<<n)-1)^U)
    if example is None:example=(r,((1<<n)-1)^U)
 return survive,fail,example
if __name__=='__main__':
 levels=[{0:()}]
 for n in range(1,9):
    d={}
    for g in levels[-1].values():
        for b in extensions(g):d.setdefault(key(b),b)
    levels.append(d)
 for n in range(8,0,-1):
    totals=[0,0];hit=0;first=None
    for code,g in levels[n].items():
        a,b,ex=audit(g);totals[0]+=a;totals[1]+=b;hit+=bool(b)
        if ex and first is None:first=(g,ex)
    print(n,len(levels[n]),totals,hit,flush=True)
    if first:
        g,(r,miss)=first;edges=[(i,j) for i,j in combinations(range(n),2) if g[i]>>j&1];print('B',edges,'rows',[[i for i in range(n) if m>>i&1] for m in r],'miss',[i for i in range(n) if miss>>i&1]);break
