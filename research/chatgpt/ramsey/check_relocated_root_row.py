"""Partial forward decoder: site in seed versus site in a reflected copy.
Predictions use no completion, coordinate labels, or solver. The separate audit
checks the root rule and its proposed extension to other seed sites.
"""
from itertools import combinations
from check_meet_project_step import foot, join


def edge(p,q):return tuple(sorted((p,q)))
def delta(p,q):return tuple(a-b for a,b in zip(p,q))
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def det(u,v):return u[0]*v[1]-u[1]*v[0]
def active(i,j):return (i-j)%5 in (1,4)


def predict(seed,i):
    u=seed[i]; direction=delta(seed[1],seed[0]); row={x:active(i,j) for j,x in enumerate(seed) if j!=i}
    for k in range(1,5):
        m=join(seed[k],seed[(k+1)%5]); copy=[tuple(2*a-b for a,b in zip(foot(x,m),x)) for x in seed]
        moved=copy[i]; d=delta(moved,u)
        for j,x in enumerate(copy):
            if x in seed:continue
            assert x not in row
            if moved==u: red=active(i,j)
            elif det(direction,d)!=0: red=det(direction,delta(x,moved))==0
            else: red=0<dot(delta(x,u),d)<dot(d,d)
            row[x]=red
    assert len(row)==16
    return {edge(u,x):b for x,b in row.items()}


def audit():
    from check_mark_length_completion import V, setup, Solver
    sites,base,ordered,metric=setup(); idx={e:i+1 for i,e in enumerate(combinations(sites,2))}
    clauses=[]
    for f in combinations(sites,4):
        r=[idx[e] for e in combinations(f,2)];clauses.extend((r,[-k for k in r]))
    def models(*sources):
        pins=[[idx[e] if b else -idx[e]] for table in sources for e,b in table.items()]
        with Solver(name='cadical195',bootstrap_with=clauses+pins) as s:return list(s.enum_models())
    (ref,)=models(ordered,metric); truth={e:i in ref for e,i in idx.items()}
    for i,u in enumerate(V):
        row=predict(V,i); diff=[e for e,b in row.items() if b!=truth[e]]
        print('seed',i,'correct',16-len(diff),'/ 16','first mismatch:',diff[:1]);
        if i==0:
            assert not diff
            print('completions with root but no length rule: base',len(models(base,row)),'ordered',len(models(ordered,row)))

if __name__=='__main__':audit()
