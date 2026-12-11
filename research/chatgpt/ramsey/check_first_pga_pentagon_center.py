"""Exact regular-pentagon realization. Coordinates are complex affine points;
their line equations are the coefficients of plane PGA line blades. The
unique solution of two independent line equations is their PGA meet.
Use Z[z]/(1+z+z^2+z^3+z^4), with z a primitive fifth root of unity.
"""
from itertools import combinations
from check_first_pga_product import encode,gp
from check_first_pentagon_incidence_return import initial_pair,two_arm_step,shared_square


def elem(coeff):
    v=[0]*5
    for i,a in enumerate(coeff): v[i%5]+=a
    return tuple(x-v[4] for x in v[:4])


def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(x,y):
    v=[0]*7
    for i,a in enumerate(x):
        for j,b in enumerate(y): v[i+j]+=a*b
    return elem(v)
def conj(x): return elem([x[0],0,x[3],x[2],x[1]])
def norm(x): return mul(x,conj(x))


def audit():
    seed,_=two_arm_step(initial_pair()); mark=(0,1); ref,_,_=shared_square(seed,mark)
    cycle=[0,1]
    while len(cycle)<5:
        nxt,=seed[cycle[-1]]-{cycle[-2]};cycle.append(nxt)
    # Use a translated pentagon so the coordinate origin is not the answer.
    t=elem([3,2]); points={i:sub(t,elem([0]*k+[1])) for k,i in enumerate(cycle)}
    dist=lambda a,b:norm(sub(a,b)); u,v,w=[points[i] for i in cycle[:3]]
    # Certify the meet by substitution and independence of the two normals.
    # t comes from the fixture, not from the reference graph or its new row.
    assert dist(t,u)==dist(t,v)==dist(t,w)
    d=mul(sub(v,u),conj(sub(w,v)));assert d!=conj(d)
    first_length=dist(u,v);points[5]=t
    graph=[{j for j in points if j!=i and dist(points[i],points[j])==first_length} for i in range(6)]
    assert graph[:5]==seed and graph[5]==set()
    assert graph==[r&set(range(6)) for r in ref[:6]]
    A=encode(seed,mark);B=encode(graph,mark);delta=B[1]^A[1]
    assert delta.bit_count()==11 and not A[1]&delta
    for _ in range(2):
        assert gp(A,(1,delta))==B and gp(B,(1,-delta))==A
    print('unique bisector meet; all 15 pair signs agree; both round trips exact')

if __name__=='__main__':audit()
