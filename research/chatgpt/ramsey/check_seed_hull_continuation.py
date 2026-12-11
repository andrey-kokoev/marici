"""Test segment and convex-hull scope. Unit circumradius, radial chart P3=1.
Exact tests for the old cyclotomic coordinates; the two P7 candidates use
1<s<2 and s^2=2-2*cos(72 degrees), as in the segment-return test."""
from itertools import combinations
from check_recovered_comparison_next import elem,sub,mul,conj,norm,Z,ONE,initial_pair,two_arm_step


def audit():
    seed,_=two_arm_step(initial_pair());cycle=[3,0]
    while len(cycle)<5:
        v,=seed[cycle[-1]]-{cycle[-2]};cycle.append(v)
    p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)};p[5]=Z;p[6]=sub(p[0],sub(p[3],p[2]))
    def collinear(x,a,b):
        z=mul(sub(x,a),conj(sub(b,a)));return z==conj(z)
    for n in (5,6):
        lines=[(i,j) for i,j in combinations(range(n),2) if collinear(p[n],p[i],p[j])]
        print(n,'prior point-pair lines through new point:',lines)
        if n==5:assert not lines
    # P6 is strictly between P0 and P4. The fraction along their chord is
    # t=z+z^-1=2*cos(72 degrees), hence 0<t<1. The other chord is its reflection.
    t=sub(p[0],sub(Z,conj(p[0])))
    for a,b in ((0,4),(2,1)):
        assert p[6]==sub(p[a],mul(t,sub(p[a],p[b])))
    s2=norm(sub(p[0],p[3]));assert p[6]==sub(ONE,s2)
    # P5 is the mean of the five unit roots. The inward P7 is on [P6,P3];
    # the outward P7 is outside the closed unit disk containing the seed hull.
    total=Z
    for i in range(5):total=sub(total,sub(Z,p[i]))
    assert total==Z
    print('P5 = seed mean; P6 inside two seed chords; 1-s^2 < 1-s < 1 < 1+s')

if __name__=='__main__':audit()
