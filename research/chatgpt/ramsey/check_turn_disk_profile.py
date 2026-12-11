"""Test a search-free projection-sign decoder. Exact integer arithmetic."""
from itertools import combinations


def profile(p,q,sites):
    dots=[sum((a-c)*(b-c) for a,b,c in zip(p,q,z)) for z in sites if z not in (p,q)]
    return sum(d<0 for d in dots), dots.count(0)


def red(p,q,sites):
    return sum(profile(p,q,sites))%2==0


if __name__=='__main__':
    seed=((-1,0),(1,0),(1,1),(0,2),(-1,2))
    sites={(0,0)}; orbit=seed
    for _ in range(4):
        sites.update(orbit); orbit=[(-y,x) for x,y in orbit]
    assert len(sites)==17
    assert all(red(seed[i],seed[j],seed)==(j-i in (1,4)) for i,j in combinations(range(5),2))
    p,q,r,s,a=seed
    assert profile(p,r,seed)==profile(r,s,sites)==(0,1)
    counts=[sum(red(x,y,sites) for x,y in combinations(four,2)) for four in combinations(sites,4)]
    print('input signs correct; red fours:',counts.count(6),'blue fours:',counts.count(0))
