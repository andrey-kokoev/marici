"""One local row test on the directed corner-arm frame. No destination input.
Compare the output with both independently built layers only after selection."""
from itertools import combinations
from check_cross_route_return import initial_pair,two_arm_step,shared_square,spoke_layer,complementing_turn


def clique_size(g,vs,first):
    return next(
        k for k in range(len(vs),-1,-1) if any(all((v in g[u])==first for u,v in combinations(q,2)) for q in combinations(vs,k)))


def step(g,C,U,i):
    V=set(range(len(g))); bounds=[clique_size(g,V,b) for b in (True,False)]
    assert len(C)==len(U)==4 and set(C)|set(U)==V
    j=(i+1)%4; free=(C[j],U[j]); base={C[i],U[(i+2)%4],U[(i+3)%4]}
    out=[]
    for k in range(3):
        for add in combinations(free,k):
            r=base|set(add)
            gain=tuple(max(0,1+clique_size(g,part,b)-old) for part,b,old in zip((r,V-r),(True,False),bounds))
            out.append((r,gain))
    return out


def audit():
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1)); V=set(range(8))
    choices=[step(g,C,U,i) for i in range(4)]
    layers=spoke_layer(g,C,U),complementing_turn(g,C,U)[0]
    for i,table in enumerate(choices):
        assert [gain for r,gain in table]==[(0,1),(1,1),(1,1),(1,0)]
        good=[r for r,gain in table if sum(gain)==1]
        assert good==[layers[0][8+i]&V,layers[1][8+2*i]&V]
    print('frame',C,U,'rows and clique-size increases',choices[0])

if __name__=='__main__': audit()
