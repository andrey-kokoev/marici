"""Reverse the recorded [4,5] extension: keep all other rows and ask whether
16 can miss 1. Allow every exterior contact and all links to later vertices
to vary. Keep the other pivot-side and intrabatch marks of 16 fixed."""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,run
p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));H={i for i in range(13) if not m[i,13]};R={i for i in range(16) if m[i,16]};edge=lambda i,j:m[tuple(sorted((i,j)))];
for end in range(17,25):
    W=set(range(end))-{16};free=sorted(H|set(range(17,end)));fixed=W-set(free)-{1};out=[]
    for b in (True,False):
        first=(R&fixed)|({1} if b else set());second=(fixed|{1})-first;need=[]
        for k,c in ((3,True),(4,False)):
            for q in combinations(sorted(W-(second if c else first)),k):
                if all(edge(i,j)==c for i,j in combinations(q,2)):
                    need.append((sum(1<<free.index(v) for v in q if v in free),c))
        valid=[s for s in range(1<<len(free)) if all((s&t!=t if c else s&t!=0) for t,c in need)];proj={tuple(v for j,v in enumerate(free) if v in H and s>>j&1) for s in valid};out.append((len(valid),len(proj),sorted(proj) if len(proj)<=4 else None))
    print(end,'keep vs omit (all completions, exterior rows, small list)',out)
