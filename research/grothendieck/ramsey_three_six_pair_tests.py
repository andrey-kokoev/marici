"""Compare the tight pair constraints and second-root cycle counts on the normalized interface."""
from itertools import combinations,product
from collections import Counter
A=set(range(5)); cycle=[(0,1),(1,2),(2,3),(0,3)]
S=[{i} for i in range(4)]+[set(t) for t in cycle+[(i,4) for i in range(4)]]
pairs=list(combinations(range(12),2)); bits={e:1<<i for i,e in enumerate(pairs)}
def mask(edges):return sum(bits[e] for e in edges)
def independent(t,g):return not mask(combinations(sorted(t),2))&g

def local(P):
    R=A-P; B=[i for i,s in enumerate(S) if not P&s]; E=list(combinations(B,2));free=[e for e in E if e[1]>=4 and S[e[0]].isdisjoint(S[e[1]])];fixed=mask(e for e in E if e in cycle); domain=mask(E);out=[]
    for picks in product((0,1),repeat=len(free)):
        g=fixed|mask(e for e,k in zip(free,picks) if k)
        if any(all(g&bits[e] for e in combinations(t,2)) for t in combinations(B,3)):continue
        if any(independent(t,g) and k+len(R-set().union(*(S[i] for i in t)))>=4 for k in range(1,5) for t in combinations(B,k)):continue
        out.append(g)
    return domain,out

def join(tests,x=0,d=0):
    if not tests:return True
    (m,opts),*rest=tests
    return any(join(rest,x|y,d|m) for y in opts if not (x^y)&d&m)

P=[tuple(sorted(s)) for s in S[4:]]; tests=[local(set(p)) for p in P];print('local sizes',list(zip(P,[len(o) for _,o in tests])))
for k in range(1,9):
    bad=next((ix for ix in combinations(range(8),k) if not join([tests[i] for i in ix])),None)
    if bad is not None:print('smallest incompatible group', [P[i] for i in bad]);break
else:print('all tight tests compatible')
qq=[e for e in pairs if e[0]>=4 and S[e[0]].isdisjoint(S[e[1]])];counts=Counter();stats=[]
for qedges in combinations(qq,8):
    opts=[list(combinations(set(range(4))-S[q],3-sum(q in e for e in qedges))) for q in range(4,12)]
    for rows in product(*opts):
        if any(sum(i in r for r in rows)!=2 for i in range(4)):continue
        counts['degree']+=1;g=mask([*cycle,*qedges,*[(i,q) for q,row in enumerate(rows,4) for i in row]])
        if any(all(g&bits[e] for e in combinations(t,2)) for t in combinations(range(12),3)):continue
        counts['triangle-free']+=1
        # Number shared by endpoints of each two-step path determines 4-cycles per edge.
        N=[set() for _ in range(18)]
        for a,b in [*((17,i+12) for i in A),*((i,a+12) for i,s in enumerate(S) for a in s),*(e for e in pairs if bits[e]&g)]:N[a].add(b);N[b].add(a)
        profile=lambda v:sorted(sum(len(N[v]&N[w])-1 for w in N[u]-{v}) for u in N[v])
        cyc=all(profile(v)==[3,3,3,3,4] for v in range(18));counts['cycle-pass']+=cyc
        if any(independent(t,g) for t in combinations(range(12),5)):continue
        bcounts=[sum(independent(t,g) for t in combinations([i for i,s in enumerate(S) if not s.intersection(p)],4)) for p in combinations(range(5),2)]
        stats.append((sum(bcounts),sum(x>0 for x in bcounts),cyc))
print(counts,'(witness incidences, failing pairs, cycle-pass)',stats)
