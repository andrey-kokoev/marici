"""Select the proof at t(P) from three frame lengths, without sign inputs."""
from check_hinge_pivots import family
from check_slant_hinges_free_cut import geom,k
from check_no_left_top_signs import data


def differences(p,g):
    P,Q,R,S,N=p
    def sq(a,b):return sum((x[0]-y[0])**2 for x,y in zip(a,b))
    return (sq(g(0,P),g(1,P))-sq(P,Q),sq(S,N)-sq(Q,R),sq(g(0,N),g(1,P))-sq(P,Q))


def run():
    assert differences(*geom(k))==(-4*(4*k-7)/(1+k*k),-(k-3)*(k-1),4*(k*k-6*k+4)/(1+k*k))
    counts=[0,0,0]
    for (ds,_),(_,t) in zip(family((0,1,2),tag=differences),data(),strict=True):
        a,b,c=[x==x-x for x in ds];assert sum((a,b,c))<=1
        proof=4 if a else 6 if b or c else None
        assert (proof is not None)==(t[1,14]==2)
        if proof:assert (t[1,11],t[4,14])==((2,1) if proof==4 else (1,2))
        counts[(None,4,6).index(proof)]+=1
    assert counts==[13,1,2];print('Neither, four, six:',counts)

if __name__=='__main__':run()
