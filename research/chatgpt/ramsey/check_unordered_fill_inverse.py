"""Forget insertion order, not the seed incidences. Read both slots from the centre."""
from collections import Counter
from itertools import product
from ramsey_relational_extensions import next_states


def audit():
    o,x,y=5,6,7;rim=set(range(5));base={i:{(i-1)%5,(i+1)%5} for i in rim};base[o]=set()
    for tail,d in product(rim,(-1,1)):
        a,h,n,b,w=[(tail+i*d)%5 for i in range(5)];m=a,h;s={a:b,b:a,h:n,n:h,w:w,o:o};hist=Counter();types={}
        for G,_ in next_states(base,m,x,(3,4)):
            for H,_ in next_states(G,m,y,(3,4)):
                slots=H[o];assert slots=={x,y} and y not in H[x]
                before={v:ns-slots for v,ns in H.items() if v not in slots};assert before==base
                key=frozenset(H[v] for v in slots);assert len(key)==2
                hist[key]+=1;image=lambda r:frozenset(s[i] for i in r)
                if frozenset(image(r) for r in key)==key:
                    types[key]='fixed' if all(image(r)==r for r in key) else 'exchanged'
        assert len(hist)==10 and set(hist.values())=={2} and Counter(types.values())=={'fixed':1,'exchanged':1}
    print('All ten marks: 20 histories -> 10 unordered fills -> 2 reflection-preserving fills; batch inverse exact.')

if __name__=='__main__':audit()
