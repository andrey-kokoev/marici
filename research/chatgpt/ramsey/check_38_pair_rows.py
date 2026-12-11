"""Pair consistency for complete local row domains. Does not choose a coloring."""
from check_38_joint_rows import joint,check,profiles


def paired(s,edges,clauses,allowed,red,D,on_stable=None):
    n=len(s); initial=sum(map(len,D)); starts=red.bit_count()
    stars=[sum(b for e,b in edges.items() if v in e) for v in range(n)]
    ends={b:e for e,b in edges.items()}
    rules=[[set() for _ in s] for _ in s]
    def neighbors(mask,i):
        return sum(1<<w for w in range(n) if w!=i and mask&edges[min(w,i),max(w,i)])
    for c in clauses:
        if red&c:continue
        a=c&allowed
        for i in ends[a&-a]:
            rest=a&~stars[i]
            if not rest:continue
            for j in ends[rest&-rest]:
                if rest&~stars[j] or not(a&~stars[j]):continue
                x,y=neighbors(a,i),neighbors(a,j)
                rules[i][j].add((x,y));rules[j][i].add((y,x))
    # For each j, bit t represents the t-th row option in D[j].
    live=[(1<<len(d))-1 for d in D]; by=[[sum(1<<t for t,r in enumerate(d) if r>>w&1) for w in range(n)] for d in D]
    tests=[[[] for _ in s] for _ in s]
    for i in range(n):
        for j in range(n):
            for x,y in rules[i][j]:
                ok=0
                for w in range(n):
                    if y>>w&1:ok|=by[j][w]
                tests[i][j].append((x,ok))
    rounds=0
    while True:
        rounds+=1;changed=False
        for i,d in enumerate(D):
            keep=0
            for t,r in enumerate(d):
                if not live[i]>>t&1:continue
                for j in range(n):
                    if j==i:continue
                    if r>>j&1:
                        ok=live[j]&by[j][i]; b=r&~(1<<j)
                        while ok and b:
                            w=b&-b;b^=w;ok &= ~by[j][w.bit_length()-1]
                    else:ok=live[j]&~by[j][i]
                    for x,hit in tests[i][j]:
                        if not ok:break
                        if not r&x:ok &= hit
                    if not ok:break
                else:keep |= 1<<t
            if not keep:return ('rejected', starts,initial,0,rounds)
            if live[i]!=keep:live[i]=keep;changed=True
        if not changed:
            if on_stable:return on_stable(s,edges,clauses,allowed,red,[[r for t,r in enumerate(d) if live[i]>>t&1] for i,d in enumerate(D)],tests,by,live,D)
            return ('open',starts,initial,sum(a.bit_count() for a in live),rounds)

if __name__=='__main__':
    def record(s):
        r=check(s,lambda *a:joint(*a,on_stable=paired))
        if len(r)>2:print(*r,flush=True)
    profiles(6,record)
