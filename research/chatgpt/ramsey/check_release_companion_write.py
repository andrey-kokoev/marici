"""Can the writer use one fixed cost-minimal companion for all passing
first rows? Test mutual SECOND only. Its obstruction is a common missed old
second triangle. Do not test any extension past the companion."""
from itertools import combinations as K
from check_spoke_five_release_records import run,enum

def audit(route,d):
    g=run(route,False);F=set.intersection(*g[24:]);V=set(range(28));X=enum(g,F,d,[]);Y=sorted(set(enum(g,F,d+1,[25])+enum(g,F,d+1,[26])),key=sorted)
    triangles=[set(t) for t in K(range(28),3) if all(j not in g[i] for i,j in K(t,2))];wk={y:[t for t in triangles if not t&y] for y in Y};cov={y:{x for x in X if all(x&t for t in ts)} for y,ts in wk.items()};allx=set.union(*cov.values());best=max(cov,key=lambda y:len(cov[y]));print(route,len(X),len(Y),'pass',len(allx),'best',len(cov[best]),'common writer count',sum(w==allx for w in cov.values()));print('best meets',sorted(best),'miss F',sorted(F-best),'common across first rows',sorted(set.intersection(*map(set,X))))
    if route==(4,4):
        M={5,6,8,10,14,15,18,19,20,27};writer=frozenset(V-(M|{26}));required=({6,8},{6,10},{8,15},{10,14},{10,15});assert writer in cov and cov[writer]=={x for x in X if all(x&e for e in required)}==allx and not any(26 in t for t in wk[writer]);print('triangles after adding 26',len(wk[writer]),'new triangles',sum(26 in t for t in wk[writer]))
    else:assert all(w==set(X) for w in cov.values())
    left=allx.copy();chosen=[]
    while left:
        y=max(Y,key=lambda y:len(left&cov[y]));chosen.append(y);left-=cov[y]
    print('greedy writers',len(chosen),[(sorted(y-F),len(cov[y])) for y in chosen]);return X,Y,cov,allx
if __name__=='__main__':audit((4,4),4);audit((3,5),6)
