"""Exhaust all sites with >=2 old rim contacts, not just the recorded row.
Midpoint directions of two unit rim vectors bisect their angular separation.
If a site meets the centre at side length s and both rim points at s, then
4 s^2 cos^2(half separation) = 1. Compute in Q(sqrt(5))."""
from fractions import Fraction as F
from itertools import combinations


def mul(x,y):
    a,b=x;c,d=y
    return a*c+5*b*d,a*d+b*c


def audit():
    s2=(F(5,2),F(-1,2))  # 2-2*cos(72 degrees)
    twice_cos_sq={1:(F(3,2),F(1,2)),2:(F(3,2),F(-1,2))} # (2 cos(half angle))^2
    counts={}
    for i,j in combinations(range(5),2):
        gap=min(j-i,5-(j-i));value=mul(s2,twice_cos_sq[gap]);assert value!=(1,0)
        counts[value]=counts.get(value,0)+1
    assert counts=={(F(5,2),F(1,2)):5,(5,-2):5}
    print('All ten rim pairs excluded at centre distance s:',counts)

if __name__=='__main__': audit()
