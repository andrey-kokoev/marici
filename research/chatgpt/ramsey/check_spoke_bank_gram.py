"""Exploration: exact common-blue pair demands on the opposite bank."""
from itertools import combinations

def check(contacts):
    sites = range(8)  # ce,cw,se,cs,sw in blue cycle order; end,mid,far
    def blue(i,j):
        if i>j: return blue(j,i)
        if j<5: return (j-i)%5 in (1,4)
        if i<5: return contacts[i]==j
        return j-i==1
    pairs=list(combinations(sites,2))
    # Pivot is blue to all. Adjacent blue pair has 3 common blue
    # neighbors, nonadjacent pair 4, at the diagonal capacity bound.
    demand=[(3 if blue(i,j) else 4)-1-sum(blue(i,k) and blue(j,k) for k in sites) for i,j in pairs]
    def legal(row):
        return all(any(blue(i,j) for i,j in combinations(t,2)) for t in combinations(set(sites)-set(row),3))
    rows=[r for r in combinations(sites,4) if legal(r)]
    masks={r:[k for k,(i,j) in enumerate(pairs) if i in r and j in r] for r in rows}
    # Opposite south spoke, north corner (fixed old contacts).
    def solve(d,n,lo):
        if not n: return int(not any(d))
        total=0
        for a in range(lo,len(rows)):
            m=masks[rows[a]]
            if all(d[k]>0 for k in m):
                e=d.copy()
                for k in m: e[k]-=1
                total+=solve(e,n-1,a)
        return total
    total=0
    for r in rows:
        if set(r)&set(range(5))!={2,3,4}: continue
        d=demand.copy()
        for row in [(0,1,2,4),r]:
            for k in masks[row]: d[k]-=1
        if min(d)>=0: total+=solve(d,6,0)
    return total

if __name__=='__main__':
    for name,c in [('reference',(5,7,6,5,7)),('alternative',(5,6,7,5,7))]:
        print(name, check(c))
