"""Trace one priority rule from a marked pentagon; never resolve ties by ID."""
from itertools import permutations, combinations
from ramsey_relational_extensions import next_states


def pairs(g,m):
    a,b=m; found=set(); count=0
    for rest in permutations(set(g)-{a,b},3):
        path=(a,b)+rest
        if all((path[j] in g[path[i]])==(j-i in (1,4)) for i,j in combinations(range(5),2)):
            # In the directed cycle (a,b,c,d,e), the reflection exchanging
            # b and c sends a to d. Count distinct pairs, not chart names.
            found.add((a,path[3]));count+=1
    return found,count


def step(g,m,x,future,bounds):
    P,n=pairs(g,m); entries=[]
    for h,_ in next_states(g,m,x,bounds):
        row=h[x];score=(sum(1 for _ in next_states(h,m,future,bounds)), -len(row),
                        sum(a in row and b in row for a,b in P))
        entries.append((score,h))
    ties=[]
    for i in range(1,4):
        best=max(s[:i] for s,_ in entries);ties.append(sum(s[:i]==best for s,_ in entries))
    winner,=[h for s,h in entries if s==max(v for v,_ in entries)]
    return winner,n,len(P),ties


def audit():
    from ramsey_forward_constructor import forward_stages
    ref=list(forward_stages(3,4,2))[-1]; original={i:ref[i]&set(range(5)) for i in range(5)}
    for k,p in enumerate(permutations('abcde')):
        labels=p+('x','y','z');m=p[0],p[1];g={p[i]:{p[j] for j in ns} for i,ns in original.items()}
        for i in range(5,8):
            g,n,np,ties=step(g,m,labels[i],'fresh',(3,4));assert all(g[labels[j]]=={labels[v] for v in ref[j] if v<=i} for j in range(i+1))
            if not k:print(i,n,np,ties)
    print('all 120 seed renamings passed')

if __name__=='__main__':audit()
