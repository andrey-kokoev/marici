"""Test the cubic on the two-state linear lift of the verified 6 <-> 7 move.
Use column coordinates in the basis [marked order 6, marked order 7]."""
from check_second_pga_incidence_return import audit as check_witnesses


def swap(x):
    a,b=x
    return b,a


def audit():
    check_witnesses()
    for x in [(1,0),(0,1)]:
        lhs=swap(swap(swap(x)))
        rhs=tuple(3*v+w for v,w in zip(swap(x),x))
        assert swap(swap(x))==x and lhs!=rhs
        print(x,'T^3',lhs,'3T+I',rhs)

if __name__=='__main__': audit()
