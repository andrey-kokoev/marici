"""Separate head coverage from tail coverage, and test partial outer rows for the latter."""
from itertools import combinations
from check_cover_mark_locality import graph,state,up,updated,third_y_row
from check_parent_miss_capacity import solve_n


def frame(mark):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};s=up(up(state(seed,mark,None)));g=graph(s)
    for i,row in enumerate(updated(s,third_y_row),17):
        for v in row:g[v].add(i)
        g[i]=set(row)
    return g


def run(mark):
    g=frame(mark);tail,head=mark;c,=(v for v in range(8,17) if {5,6,7}<=g[v]);b,=g[18]&g[19];assert all(j not in g[i] for i,j in combinations((b,c,head),2))
    one,v,_=solve_n(g,1);two,u,new=solve_n(g,2);p=[-v[c,20],-v[19,20]];pair=[z*u[i,x] for x in new for i,z in [(c,-1),(18,1),(19,1),(tail,-1)]]
    def forced(extra):
        a=p+extra;assert one.solve(assumptions=a);return [{i for i in g if not one.solve(assumptions=a+[v[i,20]*(1 if not y else -1)])} for y in (0,1)]
    def allowed(f,colors):
        # Add only old contacts of the outer site which are known from f.
        clauses=[]
        for x,y in zip(new,colors):
            for q in combinations(sorted(f[y]),2 if y else 3):
                if all((j in g[i])==y for i,j in combinations(q,2)):clauses.append([u[i,x]*(-1 if y else 1) for i in q])
        if colors==(0,0):
            for i,j in combinations(sorted(f[0]),2):
                if j not in g[i]:clauses.append([u[w,x] for w in (i,j) for x in new])
        gate=two.nof_vars()+1
        for cl in clauses:two.add_clause([-gate]+cl)
        ok=two.solve(assumptions=pair+[gate]);two.add_clause([-gate]);return ok
    with one,two:
        assert two.solve(assumptions=pair)
        f=forced([]);assert [allowed(f,cc) for cc in [(0,0),(0,1),(1,1)]]==[False,True,False]
        splits=[]
        for i in sorted(set(g)-set.union(*f)):
            if all(not allowed(forced([z*v[i,20]]),(0,1)) for z in (-1,1)):splits.append(i)
        assert splits==[8]
        print(mark,'outer contacts which suffice to split the mixed case',splits)

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):run((i,j))
