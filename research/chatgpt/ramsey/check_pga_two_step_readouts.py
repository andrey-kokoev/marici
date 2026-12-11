"""Three fixed predicates on one proposed realization. Compare all pairs."""
from itertools import combinations
from check_first_pga_pentagon_center import elem,sub,mul,conj,norm
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square


def audit():
    seed,_=two_arm_step(initial_pair());g,_,_=shared_square(seed,(0,1));cycle=[0,1]
    while len(cycle)<5:
        x,=seed[cycle[-1]]-{cycle[-2]};cycle.append(x)
    O=elem([]);R2=elem([1]);p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)}
    p[5]=O;p[6]=sub(p[0],sub(p[3],p[2]))
    side2=norm(sub(p[0],p[1])); inner2=norm(p[6])
    for i,j in combinations(range(7),2):
        d=norm(sub(p[i],p[j])); side=d==side2
        # On this seven-site domain, only O and point 6 are off the rim.
        off=lambda i:norm(p[i])!=R2
        tests=(side or d==inner2,side or (off(i) and off(j)),
               side or (off(i) and off(j) and O in (p[i],p[j])))
        assert all(v==(j in g[i]) for v in tests),(i,j,tests)
    print('3 fixed predicates x 21 pairs: exact agreement')

if __name__=='__main__':audit()
