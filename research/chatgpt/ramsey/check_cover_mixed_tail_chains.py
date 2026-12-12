"""Old-clique deductions for the A--9 = Y branch of the mixed tail proof."""
from itertools import combinations
from check_cover_mixed_cliques import frame,transport


def check(g):
    for x8 in (0,1):
        # Work on X and A only. A--X is N. Earlier mark and pivot lemmas supply their pins.
        X,A=20,21
        facts={tuple(sorted((i,j))):y for i,j,y in [(X,0,0),(X,1,0),(X,13,0),(X,19,0),(X,8,x8),(A,0,0),(A,13,0),(A,19,1),(A,9,1),(A,X,0)]}
        def step(q,edge=None):
            y=len(q)==4;unknown=[]
            for i,j in combinations(sorted(q),2):
                if j<20:assert (j in g[i])==y
                elif (i,j) in facts:assert facts[i,j]==y
                else:unknown.append((i,j))
            if edge is None:assert not unknown
            else:assert unknown==[edge];facts[edge]=not y
        def row(v,chain):
            for dest,*others in chain:step([v,dest,*others],(dest,v))
        if not x8:
            row(X,[(14,0,8,19),(17,0,8,19),(9,1,13,19),(10,9,17),(15,14,17),(11,10,13,19),(3,11,14),(5,11,14)])
        else:
            row(X,[(9,1,13,19),(2,8,9),(5,8,9),(10,8,9),(17,0,2,5),(14,0,2,19),(11,2,10,19),(3,11,14),(12,8,11),(16,9,17),(15,14,17)])
        # If A meets 15, it misses 3. With X it must then meet both 1 and 10.
        save=facts.copy();facts[15,A]=1;row(A,[(3,15,19)]);step([X,A,1,3,13],(1,A));step([X,A,3,10,13],(10,A));step([A,1,10,15]);facts=save;facts[15,A]=0
        step([X,A,0,5,15],(5,A));row(A,[(8,5,9)])
        if not x8:step([X,A,0,8,15]);continue
        row(A,[(7,5,19),(16,5,9)]);step([X,A,12,15,16],(12,A));facts[11,A]=1;row(A,[(3,11,12),(17,0,3,7),(10,9,17)]);step([X,A,3,10,13])

if __name__=='__main__':
    g=frame((0,1));check(g)
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):transport(g,frame((i,j)),(i,j))
    print('Named clique chains passed on the reference frame; transport passed on all ten marks.')
