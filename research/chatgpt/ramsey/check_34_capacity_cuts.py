"""Predict a ceiling from old links only. Audit independently by extending
from the empty graph, with no maximum or witness supplied. Colors: bit=red.
"""
from collections import Counter
from itertools import combinations

def capacity(rows):
    # A and B are blue internally, completely red across. Outside vertices
    # cannot hit both sides with red. Return a proved total-order ceiling.
    n=len(rows);pairs=[(i,j) for i,j in combinations(range(n),2) if not rows[i]>>j&1]
    for a,b in pairs:
        common=rows[a]&rows[b]
        B=[j for j in range(n) if common>>j&1]  # automatically mutually blue
        if len(B)>=3:return 2+3+2,'pair / triple' # pair, triple, at most two outsiders
        for c,d in combinations(B,2):
            for p in range(n):
                if p not in (a,b,c,d) and not (rows[a]|rows[b]|rows[c]|rows[d])>>p&1:
                    outside_cap=2*(3-2) # at most one outsider misses each pair
                    return 2+2+1+outside_cap,'pair / pair + common blue vertex'
    return None,'no certificate'

def audit():
    counts=Counter()
    def walk(rows,ind,triples):
        n=len(rows); prediction=capacity(rows) if n==5 else None;top=n
        for s in ind:
            if any(not(s&t) for t in triples):continue
            add=[a|1<<n for a in ind if not a&s]
            top=max(top,walk(tuple(r|((s>>i&1)<<n) for i,r in enumerate(rows))+(s,),ind+add,triples+[a for a in add if a.bit_count()==3]))
        if prediction:
            upper,reason=prediction
            if upper is not None:assert top<=upper
            counts[reason,top]+=1
        return top
    print('largest legal order',walk((),[0],[]));print('certificate / actual reachable order:',sorted(counts.items()))
if __name__=='__main__':audit()
