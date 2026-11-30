"""Test every two-cover presentation on seven labels for a reverse two-edge step."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from math import factorial, prod

rows=Counter()
for word in combinations_with_replacement('xybz',5):
    x,y,b,z=map(word.count,'xybz')
    if x>y:continue
    W=set(range(5));U={i for i in W if word[i] in 'yz'};V={i for i in W if word[i] in 'xz'}
    for joined in (False,True):
        if joined and b:continue # triangle already present
        for e,f in combinations(map(set,combinations(W,2)),2):
            if e&f or not all(h&T for h in (e,f) for T in (U,V)):continue
            def alpha(T):return len(T)-int(e<=T)-int(f<=T)
            if alpha(U)>2 or alpha(V)>2 or (not joined and alpha(U&V)>1):continue
            assert not joined
            w=21*(1+(x!=y))*factorial(5)//prod(factorial(i) for i in (x,y,b,z));rows[x,y,b,z]=w;break
print(sorted(rows.items()));assert sum(rows.values())==5670 and len(rows)==4
