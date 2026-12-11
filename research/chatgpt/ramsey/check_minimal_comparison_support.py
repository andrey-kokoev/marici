"""Uniform decoder trial: enumerate every embedding of the expected record
shape, allowing additional contacts. Filter by agreement, then inclusion.
Shapes are supplied, not derived. No target row is used in either filter."""
from itertools import permutations
from collections import Counter
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from ramsey_relational_extensions import next_states


def audit():
    seed,_=two_arm_step(initial_pair());stats=Counter()
    for a,ns in enumerate(seed):
        for h in ns:
            n,=seed[h]-{a};b,=seed[n]-{h};c,=seed[a]&seed[b];m=a,h
            ref,_,_=shared_square(seed,m);o,=[v for v in range(6) if not ref[v]&set(range(6))]
            # Positive first-sign tests only. Old roles are bound by the forward
            # comparison; X is a fresh variable. No pattern forbids spare links.
            for size,pattern in [(5,[(a,h),(h,n)]),(6,[(o,'X'),('X',a),('X',b)]),(7,[(o,'X'),('X',c)])]:
                V=set(range(size));g={v:ref[v]&V for v in V}; rows=[];total=0
                bind=lambda v:size if v=='X' else v
                for G,_ in next_states(g,m,size,(3,4)):
                    total+=1
                    if all(bind(v) in G[bind(u)] for u,v in pattern):rows.append(G[size])
                minimal=[r for r in rows if not any(q<r for q in rows)]
                assert minimal==[ref[size]&V];stats[size,total,len(rows),len(minimal)]+=1
    print(stats)

if __name__=='__main__':audit()
