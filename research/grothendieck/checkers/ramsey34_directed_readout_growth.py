"""Trial interface: one edge color per unordered pair of directed return values.
No endpoint parameter. Re-solve each prefix (backtracking is allowed).
"""
from itertools import combinations, count

def T(x,y):
    if (x,y)==(1,-1):return -2
    i,j=abs(x),abs(y)
    if x<0 and y<0:return i+1 if i==j else (-i if i<j else j)
    if x>0 and y>0:return -i-(i!=1) if i==j else -max(i,j)
    p,m=max(x,y),-min(x,y);return m-p+(p<=m)

def key(i,j):return tuple(sorted((T(i,j),T(j,i))))

def solve(H):
    clauses=[(frozenset(key(i,j) for i,j in combinations(q,2)),bad) for size,bad in [(3,1),(4,0)] for q in combinations(H,size)]
    keys=sorted({key(i,j) for i,j in combinations(H,2)})
    def search(d):
        while True:
            changed=False
            for s,b in clauses:
                if any(d.get(i)==1-b for i in s):continue
                free=s-d.keys()
                if not free:return None
                if len(free)==1:d[next(iter(free))]=1-b;changed=True
            if not changed:break
        if len(d)==len(keys):return d
        k=next(k for k in keys if k not in d)
        for v in (0,1):
            r=search(d|{k:v})
            if r is not None:return r
    return search({})

if __name__=='__main__':
    H=[1,-1]; pending=[];last=None
    for n in count(2):
        d=solve(H);print(H,'readout classes',len({key(*p) for p in combinations(H,2)}),'possible',d is not None)
        if d is None:
            # Universal certificate, independent of the readout. R(3,3)=6:
            # a blue neighborhood has at most 5 vertices, a red one at most 3.
            lo=n-1-5;hi=3
            proved=lo>hi or (lo==hi and n*lo%2==1)
            print('unrestricted degree interval',lo,hi,'universal stop',proved)
            assert proved, 'decoder failure is not a Ramsey upper bound'
            break
        last=(H[:],d)
        for x in H:
            for y in H[1:2]+H[:1]+H[2:]:
                z=T(x,y)
                if z not in H and z not in pending:pending.append(z)
        if not pending:break
        H.append(pending.pop(0))
    H,d=last;E={e for e in combinations(H,2) if d[key(*e)]}
    for k,b in [(3,True),(4,False)]:assert not any(all((p in E)==b for p in combinations(q,2)) for q in combinations(H,k))
    print('last witness red edges',sorted(E))
