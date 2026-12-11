"""Read a comparison axis from each slot, without the directed mark."""
from collections import Counter
from itertools import permutations,product
from ramsey_relational_extensions import next_states


def audit():
    rim=tuple(range(5));o,x,y=5,6,7;base={v:{(v-1)%5,(v+1)%5} for v in rim};base[o]=set()
    axes=[p for p in permutations(rim) if sum(p[v]==v for v in rim)==1 and all({p[j] for j in base[v]}==base[p[v]] for v in rim)]
    def read(row):
        R=row-{o};p,=[p for p in axes if {p[v] for v in R}==R];return p
    for a,d in product(rim,(-1,1)):
        h=(a+d)%5;n,=base[h]-{a};prior,=[p for p in axes if p[h]==n and p[n]==h];m=a,h;stats=Counter();wins=[]
        for g,_ in next_states(base,m,x,(3,4)):
            for end,_ in next_states(g,m,y,(3,4)):
                pair=read(end[x]),read(end[y]);stats[sum(p==prior for p in pair)]+=1
                if pair==(prior,prior):wins.append(frozenset((end[x],end[y])))
        assert len(set(wins))==1 and len(wins)==2
    print('ordered fills by number of slots that recover prior axis:',sorted(stats.items()))

if __name__=='__main__':audit()
