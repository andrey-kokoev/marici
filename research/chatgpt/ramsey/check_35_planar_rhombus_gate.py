"""Exact planar unit-distance obstruction; compare the bracket-selected incidence
frame (separately audited) and separate-arm constructor over the same eight."""
from itertools import combinations
from fractions import Fraction
from check_square_incidence_lift import select_band,lift
from check_separate_arm_growth import grow,initial_pair,two_arm_step,shared_square


def rank(rows):
    basis={}
    for row in rows:
        v=list(map(Fraction,row))
        for j in sorted(basis):
            v=[a-v[j]*b for a,b in zip(v,basis[j])]
        j=next((i for i,a in enumerate(v) if a),None)
        if j is not None:basis[j]=[a/v[j] for a in v]
    return len(basis)


def audit():
    p,_=two_arm_step(initial_pair()); old=set(range(8))
    for a,r in enumerate(p):
        for b in r:
            g,C,U=shared_square(p,(a,b));f=select_band(g,(a,b),set(range(5)))
            h,tr=lift(g,f,(3,5)); ref=grow(g,C,U,(3,5)); assert len(tr.forced)==10
            ids={frozenset(ref[i]&old):i for i in range(8,13)}
            iso=list(range(8))+[ids[frozenset(h[i]&old)] for i in range(8,13)]
            assert len(set(iso))==13 and all({iso[v] for v in h[i]}==ref[iso[i]] for i in range(13))
            rows=[]
            for i,j in combinations(range(13),2):
                for x,y in combinations(h[i]&h[j],2):
                    if i<min(x,y):rows.append([int(v in (i,j))-int(v in (x,y)) for v in range(13)])
            assert len(rows)==13 and all(sum(row)==0 for row in rows) and rank(rows)==12
    print('Ten marks: same marked extension; 10 forced internal links; 13 rhombus equations, rank 12.')

if __name__=='__main__':audit()
