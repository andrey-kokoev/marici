"""At n=13 the root must have four true partners and eight false partners.
Generate the (3,4)-legal B cores from empty rather than assume R(3,5). Count
unordered multisets of rows (so repetitions are included) for each fixed core."""
from itertools import combinations
from ramsey_typed_overlap_growth import extensions,key

def cores():
 d={0:()}
 for _ in range(8):
    nxt={}
    for g in d.values():
        for b in extensions(g):nxt.setdefault(key(b),b)
    d=nxt
 return d

def audit(g):
 E=[(1<<i)|(1<<j) for i,j in combinations(range(8),2) if g[i]>>j&1];R=[m for m in range(256) if all(m&e!=e for e in E)];I={k:[p for p in R if p.bit_count()==k] for k in (1,2,3)}
 def hits(m,k):return all(m&p for p in I[k])
 pairs={(r,s) for r in R for s in R if hits(r|s,3)};stats=[0]*5;ex=None
 for i,r in enumerate(R):
    for j in range(i,len(R)):
        s=R[j]
        if (r,s) not in pairs:continue
        for k in range(j,len(R)):
            t=R[k]
            if not all((v,t) in pairs for v in (r,s)):continue
            stats[0]+=1;stats[1]+=hits(r|s|t,2)
            for u in R[k:]:
                if not all((v,u) in pairs for v in (r,s,t)):continue
                stats[2]+=1;rows=[r,s,t,u]
                if not all(hits(a|b|c,2) for a,b,c in combinations(rows,3)):continue
                stats[3]+=1
                if r|s|t|u!=255:continue
                stats[4]+=1;ex=rows
 if ex:
    b=tuple(g[i]|sum(1<<(8+j) for j,s in enumerate(ex) if s>>i&1) for i in range(8))+tuple(s|(1<<12) for s in ex)+(15<<8,)
    for k,color in [(3,1),(5,0)]:assert not any(all((b[i]>>j)&1==color for i,j in combinations(t,2)) for t in combinations(range(13),k))
 return stats,ex
if __name__=='__main__':
 for code,g in cores().items():print(code,*audit(g),flush=True)
