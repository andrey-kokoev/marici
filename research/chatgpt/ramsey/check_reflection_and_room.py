"""Filter by comparison reflection, then count legal one-step continuations."""
from collections import Counter
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from ramsey_relational_extensions import next_states


def audit():
    seed,_=two_arm_step(initial_pair());stats=Counter()
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;n,=seed[h]-{a};b,=seed[n]-{h};w,=seed[a]&seed[b]
            swap={a:b,b:a,h:n,n:h,w:w};s=lambda i:swap.get(i,i)
            ref,_,_=shared_square(seed,m);g={i:set(r) for i,r in enumerate(seed)}
            for x in range(5,8):
                options=list(next_states(g,m,x,(3,4)))
                fixed=[G for G,_ in options if {s(i) for i in G[x]}==G[x]]
                counts=[sum(1 for _ in next_states(G,m,x+1,(3,4))) for G in fixed]
                g,=[G for G,k in zip(fixed,counts) if k==max(counts)]
                assert g[x]==ref[x]&set(range(x));stats[x,tuple(sorted(counts))]+=1
    print(stats)

if __name__=='__main__':audit()
