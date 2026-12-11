"""Test exchange/bisection classes on previously unassigned cross-copy pairs.
The PGA tests are exact integer incidence and perpendicularity tests. SAT supplies
only the target colors for the audit, not the mirror classifications.
"""
from itertools import combinations
from collections import defaultdict
from check_symmetric_copy_read import reader
from check_meet_project_step import join
from check_mark_length_completion import V, setup, Solver

axes=[None]+[join(V[i],V[(i+1)%5]) for i in range(1,5)]

def classify(l,p,q):
    a,b,c=l
    h=a*(p[0]+q[0])+b*(p[1]+q[1])-2*c # twice oriented height, unnormalized
    if h:return 'neither',(h>0)-(h<0)
    tangent=b*(q[0]-p[0])-a*(q[1]-p[1])
    return ('bisects' if tangent else 'exchanges'),0

if __name__=='__main__':
    sites,_,ordered,metric=setup(); edges=list(combinations(sites,2)); ids={e:i+1 for i,e in enumerate(edges)}
    pins=ordered|metric; clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for four in combinations(sites,4):
        r=[ids[e] for e in combinations(four,2)]; clauses.extend([r,[-x for x in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:
        assert solver.solve(); model=set(solver.get_model()); solver.add_clause([-x for x in model]);assert not solver.solve()
    origin,_,directed,_=reader(V); tables=[defaultdict(set) for _ in range(2)]
    def features(e,side=False):
        p,q=e
        return tuple(sorted((k,classify(axes[k],p,q) if side else classify(axes[k],p,q)[0],directed(u,v))
                            for u,v in ((p,q),(q,p)) for k in [origin[u][1]]))
    for e in edges:
        i,j=[origin[x][1] for x in e]
        if e in pins or not i or not j or i==j:continue
        for side,table in enumerate(tables):table[features(e,side)].add(ids[e] in model)
    for name,t in zip(('classes','with signed sides'),tables):print(name,len(t),'signatures;',sum(len(bs)>1 for bs in t.values()),'require both colors')
    blue=((-3,0),(1,3)); red=((-3,1),(1,4))
    assert all(e not in pins for e in (blue,red)) and ids[blue] not in model and ids[red] in model
    assert features(blue)==features(red) and features(blue,True)!=features(red,True)
    print('collision:',blue,red,features(blue))
