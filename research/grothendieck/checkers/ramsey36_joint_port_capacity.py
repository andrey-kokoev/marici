"""Exact rooted (3,6) port capacities on the boundary core orders 12 and 13."""
from itertools import combinations_with_replacement
from ramsey35_member_profile import catalogue


def capacity(n, edges):
    ss=[0]; adj=[0]*n
    for i,j in edges:adj[i]|=1<<j;adj[j]|=1<<i
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    maximal=[s for s in ss if all((s>>i&1) or s&a for i,a in enumerate(adj))]
    # For every nonempty blue set, mark which support types miss it.
    hazards=[(5-q.bit_count(), q) for q in ss if q]
    masks=[sum(1<<j for j,(_,q) in enumerate(hazards) if not q&s) for s in maximal]
    forbidden=[sum(1<<j for j,(budget,_) in enumerate(hazards) if budget<t) for t in range(6)]
    def visit(start,chosen,levels,goal):
        if len(chosen)==goal:return chosen
        for i in range(start,len(masks)):
            m=masks[i];old=levels;new=[old[0]]
            for t in range(1,len(chosen)+2):
                v=old[t] | (old[t-1]&m)
                if v&forbidden[t]:break
                new.append(v)
            else:
                hit=visit(i,chosen+[maximal[i]],new+[0],goal)
                if hit is not None:return hit
        return None
    for goal in range(5,-1,-1):
        r=visit(0,[],[(1<<len(hazards))-1,0],goal)
        if r is not None:
            assert all(q.bit_count()+sum(not(q&s) for s in r)<=5 for q in ss)
            return r

if __name__=='__main__':
    from collections import Counter
    for n in (12,13):
        hist=Counter()
        for idx,edges in enumerate(catalogue(n),1):
            rows=capacity(n,edges);hist[len(rows)]+=1
            print(n,idx,len(rows),[[j for j in range(n) if s>>j&1] for s in rows])
        print('histogram',n,hist)
