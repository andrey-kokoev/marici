"""Hide the second slot. Reconstruct it from the live partial state and terminal conditions."""
from itertools import combinations,product
from collections import Counter
from ramsey_relational_extensions import next_states


def audit():
    rim=set(range(5));o,x,y=5,6,7
    base={i:{(i-1)%5,(i+1)%5} for i in rim};base[o]=set();stats=Counter()
    for t,d in product(rim,(-1,1)):
        a,h,n,b,w=[(t+i*d)%5 for i in range(5)];m=a,h
        for part,_ in next_states(base,m,x,(3,4)):
            # Reader gets only the tagged partial graph and the directed mark.
            live,=part[o];seed=set(part)-{o,live}
            nn,=(part[h]&seed)-{a};bb,=(part[nn]&seed)-{h};ww,=seed-{a,h,nn,bb}
            s={a:bb,bb:a,h:nn,nn:h,ww:ww,o:o};row=part[live];mirror=frozenset(s[i] for i in row)
            completions=[]
            for end,_ in next_states(part,m,y,(3,4)):
                if live in end[y]:continue
                B=end[y];imB=frozenset(s[i] for i in B)
                if {mirror,imB}=={row,B}:completions.append(B)
            stats[(row==mirror,len(completions))]+=1
            if completions and row!=mirror:assert completions==[mirror]
    print(stats)

if __name__=='__main__':audit()
