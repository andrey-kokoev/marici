"""Symmetric fictitious play for miss-budget weights. Payoff to test S against
row C is goal*1[C misses S] - budget(S). Positive cumulative payoff on every
row certifies exclusion. Integer scaling makes all tie averages exact."""
from math import lcm,gcd
from functools import reduce
from ramsey_uniform_miss_rule import levels,parents

def game(g,k,goal,limit=5000):
 I=[s for s in range(1,1<<len(g)) if all(not(g[i]&s) for i in range(len(g)) if s>>i&1)];M=[r for r in I if not any(r!=s and r&s==r for s in I)];H=[[i for i,r in enumerate(M) if not r&s] for s in I];b=[k-1-s.bit_count() for s in I];L=lcm(*range(1,max(len(I),len(M))+1));x=[0]*len(M);y=[0]*len(I);scores=[0]*len(M);cost=0
 for t in range(limit):
    lo=min(scores);opp=[i for i,s in enumerate(scores) if s==lo];step=L//len(opp)
    for i in opp:x[i]+=step
    A=[goal*sum(x[i] for i in h)-(t+1)*L*w for h,w in zip(H,b)];best=max(A);tests=[j for j,v in enumerate(A) if v==best];step=L//len(tests)
    for j in tests:
        y[j]+=step;cost+=step*b[j]
        for i in H[j]:scores[i]+=step
    if goal*min(scores)>cost:
        div=reduce(gcd,y);y=[v//div for v in y];p=sum(v*z for v,z in zip(y,b));q=min(sum(v for v,s in zip(y,I) if not s&r) for r in M);assert p<goal*q
        return t+1,p,q,len([v for v in y if v])
 return None
if __name__=='__main__':
 ls=levels()
 for n in (12,13):
    for i,g in enumerate(parents(n,ls)):print(n,i,game(g,6,17-n),flush=True)
