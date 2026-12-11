"""Conditional tie-break audit: compare frozen unit consequences with layered support."""
from collections import Counter
from check_uniform_trace_propagation import forced_links,initial_pair,two_arm_step,shared_square,grow,extend_source


def score(h,n,prefix,target,internal):
    # forced_links uses an initial segment; relabel the marked prefix first.
    order=list(sorted(prefix))+sorted(set(range(n))-prefix)+list(range(n,len(h)))
    h=[{i for i,w in enumerate(order) if w in h[v]} for v in order]
    s=len(prefix);f=forced_links(h,n,s,target,internal);out=Counter()
    for v in range(s,n):
        for j in range(n,len(h)):
            if (v,j) in f:continue
            shared=[w for w in h[v] if w<n and f.get((w,j)) is True]
            yes=max(sum(w<s for w in shared),sum(w>=s for w in shared))>=2
            out['right' if yes==(j in h[v]) else 'wrong']+=1
    return out

if __name__=='__main__':
    p,_=two_arm_step(initial_pair());results={}
    for x,r in enumerate(p):
        for y in r:
            g,C,U=shared_square(p,(x,y));cases=[(g,5,{x,y},(3,4))]
            for via in ((3,5),(4,4)):
                h=grow(g,C,U,via);cases.append((h,8,set(range(5)),via))
                _,m,_=extend_source(h,set(range(5)),set(range(8)),via)
                end=[{j for j in range(24) if i!=j and m[tuple(sorted((i,j)))]} for i in range(24)]
                cases.append((end,len(h),set(range(8)),(4,5)))
            for h,n,pre,t in cases:
                for grant in (True,False):
                    results.setdefault((n,len(h),grant),Counter()).update(score(h,n,pre,t,grant))
    for k,v in results.items():print(k,dict(v))
