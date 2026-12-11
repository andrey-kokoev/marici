"""Test the lower boundary read on all unordered legal two-slot fills."""
from collections import Counter
from check_chart_free_chain import candidates
from check_marked_cycle_difference import difference,boundary
from check_shared_turn_chain import pent_turn


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter();examples=None
    for a in seed:
        for h in seed[a]:
            m=a,h;o=len(seed);b,w,_=pent_turn(seed,m);counts=[0]*3;rows=[]
            for g in candidates(seed,4,8):
                counts[0]+=1
                try:d=difference(g,m,o)
                except ValueError:continue
                if len(d)!=4:continue
                counts[1]+=1
                if any(d==boundary([b,w,a,x]) for x in set(g)-set(seed)-{o}):
                    counts[2]+=1;rows.append(tuple(sorted(tuple(sorted(g[x]&seed.keys())) for x in set(g)-set(seed)-{o})))
            stats[tuple(counts)]+=1
            if examples is None:examples=m,rows
    print('legal, square difference, predicted square: ',stats,'example',examples)

if __name__=='__main__':audit()
