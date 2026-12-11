"""Necessary condition for an eight to lie in ANY legal [4,4] graph on 17.
No classification, placement search or endpoint matrix is used.

A triangle-free graph with no independent four has at most eight vertices:
on nine, each degree is <=3 (neighbors independent) and >=3 (at most five
nonneighbors, by R(3,3)<=6). Nine vertices cannot all have odd degree.
Thus each color degree at each vertex of a legal [4,4] graph on 17 is 8.
Any monochrome edge has at most three same-color common neighbors since
they must be opposite-linked in pairs. There are 136 edges. The number
of monochrome triangles is C(17,3)-17*8*8/2 = 136: each mixed triangle
contributes two mixed wedges. Consequently every edge attains three.

Use sign +1 for a first link and -1 for a second link, diagonal zero.
Each sign row sums to zero. For different rows, of the 15 off-endpoint
positions, three agree in the edge's own color and four in the other;
the remaining eight disagree. Thus S S^t = 17 I - J. Border S with a
row/column of ones and diagonal 0; the resulting 18x18 matrix has Gram
17 I. Retain the border and the specified eight (principal block P).
The omitted nine columns of those nine rows form an INTEGER SQUARE matrix
B, hence 17 I - P P^t = B B^t has square determinant.
"""
from math import isqrt


def determinant(rows):
    a=[r.copy() for r in rows]; previous=sign=1
    for i in range(len(a)-1):
        p=next((j for j in range(i,len(a)) if a[j][i]),None)
        if p is None: return 0
        if p!=i: a[i],a[p]=a[p],a[i];sign=-sign
        pivot=a[i][i]
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                v=a[j][k]*pivot-a[j][i]*a[i][k]
                assert v%previous==0
                a[j][k]=v//previous
            a[j][i]=0
        previous=pivot
    return sign*a[-1][-1]


def gram_det(g):
    n=len(g); assert n==8
    P=[[0]+[1]*n]+[[1]+[0 if i==j else 1 if j in g[i] else -1 for j in range(n)] for i in range(n)]
    return determinant([[17*(i==j)-sum(x*y for x,y in zip(r,s)) for j,s in enumerate(P)] for i,r in enumerate(P)])


if __name__=='__main__':
    from ramsey_forward_constructor import initial_pair,two_arm_step
    from check_square_source_growth import shared_square
    five,_=two_arm_step(initial_pair()); former,_=two_arm_step(five)
    other,_,_=shared_square(five,(0,1))
    d=gram_det(former); assert d==79691776 and isqrt(d)**2!=d
    e=gram_det(other); assert e==2304**2
    print('Former two-arm eight excluded: determinant',d,'is 3 mod 7.')
    print('Shared square eight passes the necessary test:',e,'= 2304 squared.')
