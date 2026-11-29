"""Direct labeled model count from pair/demand incidence. No parent inputs.
A level aggregates partial assignments with identical unresolved obligations.
Replace coincident residual obligations of the same kind with one representative.
Demand ids are bit positions, so many obligations update in one operation."""
from itertools import combinations
from collections import defaultdict

def count(n,j,k,quotient=None):
    # Take pairs across the domain, not a sequence of legal induced parents.
    P=sorted(combinations(range(n),2),key=lambda e:(e[0],e[1]));N=len(P)
    D=[(kind,sum(1<<i for i,e in enumerate(P) if set(e)<=set(t))) for kind,r in enumerate((j,k)) for t in combinations(range(n),r)]
    layer={(1<<len(D))-1:1};peak=1
    for i in range(N):
        touch=[0,0];expire=0;classes=defaultdict(list);remaining=~((1<<(i+1))-1)
        for h,(kind,edges) in enumerate(D):
            if edges>>i&1:touch[kind]|=1<<h
            rest=edges&remaining
            if not rest:expire|=1<<h
            else:classes[kind,rest].append(h)
        # Only newly coincident classes need folding at this step. Each input
        # uses the canonical least id for its residual set at the previous cut.
        folds=[]
        for group in classes.values():
            first={}
            for h in group:first.setdefault(D[h][1]&(remaining|1<<i),h)
            if len(first)>1:folds.append((sum(1<<h for h in first.values()),1<<min(group)))
        nxt=defaultdict(int)
        for state,w in layer.items():
            for remove in touch: # false satisfies triple; true satisfies k-set
                s=state&~remove
                if s&expire:continue
                for group,rep in folds:
                    if s&group:s=(s&~group)|rep
                nxt[s]+=w
        layer=nxt if quotient is None else quotient(nxt,P,remaining,classes);peak=max(peak,len(layer))
    assert set(layer)<={0};return layer.get(0,0),peak

if __name__=='__main__':
 for n in range(3,10):print(n,*count(n,3,4),flush=True)
