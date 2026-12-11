"""Hide one slot; count possible forward comparisons, not just axes."""
from collections import defaultdict
from itertools import product
from ramsey_relational_extensions import next_states


def audit():
    rim=set(range(5));o,x,y=5,6,7;base={i:{(i-1)%5,(i+1)%5} for i in rim};base[o]=set();obs=defaultdict(lambda:defaultdict(set))
    for a,d in product(rim,(-1,1)):
        h=(a+d)%5;n,=base[h]-{a};b,=base[n]-{h};w,=base[a]&base[b];m=a,h;s={a:b,b:a,h:n,n:h,w:w,o:o};im=lambda R:frozenset(s[i] for i in R)
        for G,_ in next_states(base,m,x,(3,4)):
            A=G[x]
            for H,_ in next_states(G,m,y,(3,4)):
                B=H[y]
                if x in B or {im(A),im(B)}!={A,B}:continue
                mode='fixed' if im(A)==A else 'exchange'
                for scope,mark in [('none',None),('tail',a),('directed',m)]:
                    for rule in [mode,'either']:
                        obs[rule,scope][A,mark].add((a,b))
    for mode in ('fixed','exchange','either'):
        print(mode,[max(map(len,obs[mode,sc].values())) for sc in ('none','tail','directed')])

if __name__=='__main__':audit()
