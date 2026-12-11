"""Compare the two square completions at the recovered tail of each frame."""
from itertools import combinations, permutations
from ramsey_forward_constructor import initial_pair, two_arm_step


def audit():
    g,_=two_arm_step(initial_pair()); frames=0
    for a,h,c in permutations(range(5),3):
        if h not in g[a] or c not in g[h]:continue
        options=[]
        for d in set(range(5))-{a}-g[a]:
            v,=g[a]&g[d];G=[set(r) for r in g]+[set(),{a,d,5}]
            for i in G[6]:G[i].add(6)
            assert not any(all(j in G[i] for i,j in combinations(T,2)) for T in combinations(range(7),3))
            assert not any(all(j not in G[i] for i,j in combinations(T,2)) for T in combinations(range(7),4))
            leaf,=[i for i,r in enumerate(G) if len(r)==1];x,=G[leaf];end,=G[x]-{a,leaf}
            assert x==6 and end==d
            options.append((d,v))
        assert len(options)==2 and [v for d,v in options if d==c]==[h]
        if (a,h,c)==(0,1,4):print('endpoint and middle:',sorted(options))
        frames+=1
    assert frames==10
    print('two legal reversible square choices in each of ten ordered frames')

if __name__=='__main__':audit()
