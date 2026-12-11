"""Audit only: grant batch size and exact traces on the preceding carrier.
Do clique units recover the rest? Optionally even grant all internal links.
"""
from itertools import combinations
from check_separate_arm_growth import grow, initial_pair, two_arm_step, shared_square, extend_source


def forced_links(h,n,s,target,internal):
    edges=lambda q: combinations(q,2)
    f={e:j in h[i] for e in edges(range(len(h))) for i,j in [e] if j<n or i<s or (internal and i>=n)}
    clauses=[]
    for k,b in zip(target,(True,False)):
        for q in combinations(range(len(h)),k):
            if all(f.get(e,b)==b for e in edges(q)):
                clauses.append(([e for e in edges(q) if e not in f],not b))
    while True:
        before=len(f)
        for es,b in clauses:
            if any(f.get(e)==b for e in es):continue
            left=[e for e in es if e not in f]; assert left
            if len(left)==1:
                i,j=left[0];assert (j in h[i])==b;f[i,j]=b
        if before==len(f):break
    return f


def audit(h,n,s,target,internal):
    f=forced_links(h,n,s,target,internal)
    return sum((i,j) not in f for i in range(s,n) for j in range(n,len(h)))


def report(h,n,s,target):
    free=set(combinations(range(len(h)),2))
    for k,b in zip(target,(True,False)):
        for q in combinations(range(len(h)),k):
            blockers=[(i,j) for i,j in combinations(q,2) if (j in h[i])!=b]
            assert blockers
            if len(blockers)==1:free.discard(blockers[0])
    flips=sorted((i,j) for i,j in free if s<=i<n<=j)
    print(n,len(h), (n-s)*(len(h)-n),*[audit(h,n,s,target,b) for b in (False,True)],flips)

if __name__=='__main__':
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1));report(g,5,2,(3,4))
    for via in ((3,5),(4,4)):
        h=grow(g,C,U,via);report(h,8,5,via)
        _,m,_=extend_source(h,set(range(5)),set(range(8)),via)
        end=[set() for _ in range(24)]
        for (i,j),b in m.items():
            if b:end[i].add(j);end[j].add(i)
        assert [r&set(range(len(h))) for r in end[:len(h)]]==h
        report(end,len(h),8,(4,5))
