"""Apply the unchanged output reader to every legal row at each recorded input."""
from collections import Counter
from check_comparison_reads_all_moves import read_output
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from ramsey_relational_extensions import next_states


def audit():
    seed,_=two_arm_step(initial_pair());counts=Counter()
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;n,=seed[h]-{a};b,=seed[n]-{h};c,=seed[a]&seed[b]
            full,_,_=shared_square(seed,m); wants=[('edges',(a,h),(h,n)),('ends',a,b),('line and circle',(a,b),c,m)]
            o,=[i for i in range(6) if not full[i]&set(range(6))]
            for size,want in enumerate(wants,5):
                V=set(range(size));g={v:full[v]&V for v in V};matches=[];total=0
                for G,_ in next_states(g,m,size,(3,4)):
                    total+=1
                    try: got=read_output(G,m,size if size==5 else o)
                    except (ValueError,AssertionError):continue
                    if got==want:matches.append(G[size])
                assert matches==[full[size]&V],(total,matches,want)
                counts[size,total,len(matches)]+=1
    print(counts)

if __name__=='__main__':audit()
