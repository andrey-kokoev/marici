"""Five new points indexed by the inherited directed pentagon. Test every
uniform Boolean read of the two endpoint contact bits. Handle coincidence
with each endpoint separately. No target graph or target rows supplied."""
from itertools import combinations,product
from collections import Counter
from check_cross_route_return import initial_pair,two_arm_step,run


def cliques(vs,k,g,sign):
    return [sum(1<<i for i in q) for q in combinations(vs,k) if all((j in g[i])==sign for i,j in combinations(q,2))]


def audit(via):
    p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),via);V=range(24);full=(1<<24)-1
    g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in V];cy=[0,1]
    while len(cy)<5:cy.append(next(iter(p[cy[-1]]-{cy[-2]})))
    obs={(k,s):cliques(V,k,g,s) for k in (3,4,5) for s in (False,True)}
    assert not obs[4,True] and not obs[5,False];count=Counter();wins=[]
    for stride,table,e1,e2 in product((1,2),range(16),range(2),range(2)):
        rows=[]
        for i,a in enumerate(cy):
            b=cy[(i+stride)%5];rows.append(sum(1<<v for v in V if (e1 if v==a else e2 if v==b else table>>(2*(v in g[a])+(v in g[b]))&1)))
        if any(r&t==0 for r in rows for t in obs[4,False]):continue
        count['single']+=1
        for turn in (1,2):
            for i,j in combinations(range(5),2):
                sign=(j-i)%5 in (turn,5-turn);common=rows[i]&rows[j] if sign else full^(rows[i]|rows[j])
                if any(common&t==t for t in obs[3,sign]):break
            else:wins.append((stride,table,e1,e2,turn))
    print(via,'of 128 row rules:',dict(count),'five-point extensions',wins)

if __name__=='__main__':
    for via in ((3,5),(4,4)):audit(via)
