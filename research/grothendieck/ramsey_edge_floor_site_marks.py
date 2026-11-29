"""Test a core-only degree-mark relaxation for the 39-edge case. Enumerate
which core sites are globally degree four, never a contact row. Impose local
consequences of girth on low vertices and failure of an unlinked six."""
from itertools import combinations
from collections import Counter
from ramsey_uniform_miss_rule import levels,parents

def marks(g,m):
 d=[x.bit_count() for x in g];e=sum(d)//2;q=e+20-m;L=85-2*m;need=L-1-q
 if not 0<=q<=4 or not 0<=need<=12:return []
 good=[];tested=0
 for low in combinations(range(12),need):
    islow=set(low);total=[4 if i in islow else 5 for i in range(12)];contacts=[a-b for a,b in zip(total,d)];zero=[i for i,c in enumerate(contacts) if not c]
    if any(not g[i]>>j&1 for i,j in combinations(zero,2)):continue
    # Unlinked core sites i,j must leave at most eight common nonpartners
    # on all 17 sites. Their common-partner budget is d(i)+d(j)-7.
    if any((g[i]&g[j]).bit_count()>total[i]+total[j]-7 for i,j in combinations(range(12),2) if not g[i]>>j&1):continue
    # Short rows cannot overlap (their centers are low and share the root).
    # A site needing two contacts must take at least one from a long row.
    if sum(max(0,c-1) for c in contacts)>4*(4-q):continue
    # Sharpen: each site can receive at most 4-q long contacts.
    if max(contacts)>5-q:continue
    good.append(low)
 return good
if __name__=='__main__':
 for m in (38,39):
    print(m,[(sum(x.bit_count() for x in g)//2,len(marks(g,m))) for g in parents(12,levels())])
