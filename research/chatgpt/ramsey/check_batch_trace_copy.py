"""Try to transfer internal links from nearest old roles, without attachments.
Distances compare only supplied earlier traces, ignoring an old role's own
coordinate (there is no loop). No label tie-break: abstain on disagreement.
"""
from itertools import combinations
from collections import Counter
from check_uniform_trace_propagation import forced_links,initial_pair,two_arm_step,shared_square,grow,extend_source


def score(h,n,P,target):
    order=sorted(P)+sorted(set(range(n))-P)+list(range(n,len(h)))
    h=[{i for i,v in enumerate(order) if v in h[w]} for w in order]
    s=len(P);P=set(range(s));f=forced_links(h,n,s,target,False); roles={};new=range(n,len(h));out=Counter()
    for j in new:
        d=[len(((h[j]^h[v])&P)-{v}) for v in range(n)]
        roles[j]=[v for v in range(n) if d[v]==min(d)]
    for i,j in combinations(new,2):
        if (i,j) in f:out['forced']+=1;continue
        colors={v in h[u] for u in roles[i] for v in roles[j] if u!=v}
        if len(colors)!=1:out['abstain']+=1
        else:out['right' if (j in h[i]) in colors else 'wrong']+=1
    return out

if __name__=='__main__':
    p,_=two_arm_step(initial_pair()); totals={}
    for x,r in enumerate(p):
        for y in r:
            g,C,U=shared_square(p,(x,y));cases=[(g,5,{x,y},(3,4))]
            for via in ((3,5),(4,4)):
                h=grow(g,C,U,via);cases.append((h,8,set(range(5)),via))
                _,m,_=extend_source(h,set(range(5)),set(range(8)),via)
                end=[{j for j in range(24) if j!=i and m[tuple(sorted((i,j)))]} for i in range(24)]
                cases.append((end,len(h),set(range(8)),(4,5)))
            for h,n,P,t in cases:totals.setdefault((n,len(h)),Counter()).update(score(h,n,P,t))
    for k,v in totals.items():print(k,v)
