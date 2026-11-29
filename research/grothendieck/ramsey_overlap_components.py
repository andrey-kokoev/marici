"""Diagonal triangle trial. Aggregate uncolored monochromatic demands by
sign, distinct covered pairs, and number of pair-overlap components. No Ramsey
threshold or catalogue input; independently enumerate assignments at each n."""
from collections import Counter
from itertools import combinations

def counts(n):
 pairs=list(combinations(range(n),2)); m=len(pairs)
 blocks=[sum(1<<pairs.index(p) for p in combinations(t,2)) for t in combinations(range(n),3)]
 hist=Counter()
 def visit(i,covered,components,sign):
    if i==len(blocks):
        hist[sign,covered.bit_count(),len(components)]+=1;return
    visit(i+1,covered,components,sign)
    new=blocks[i];merged=new;keep=[]
    for mask in components:
        if mask&new:merged|=mask
        else:keep.append(mask)
    visit(i+1,covered|new,keep+[merged],-sign)
 visit(0,0,[],1)
 answer=sum(s*h*(1<<(m-p+c)) for (s,p,c),h in hist.items());direct=sum(all(x&t not in (0,t) for t in blocks) for x in range(1<<m));assert direct==answer and sum(hist.values())==1<<len(blocks)
 return len(blocks),len(hist),answer
if __name__=='__main__':
 for n in range(3,7): print(n,*counts(n))
