"""Search [4,5] completions on 24 keeping the 17 old vertices other than
10 and 11 fixed. Keep the inherited arm identities on the original square:
each arm attaches to its own corner only, and to the center. Keep the old
13 triangle-free. Do not pin the five finish rows or use the catalogue."""
from itertools import combinations as K
from pysat.solvers import Solver
from check_marked_round_trip import round_trip
from ramsey_forward_constructor import shared_square,initial_pair,two_arm_step
_,_,g=round_trip((3,5),return_states=True);C=shared_square(two_arm_step(initial_pair())[0],(0,1))[1];A=range(8);old=set(range(19))-{10,11};V=range(24);es=list(K(V,2));value=lambda i,j:j in g[i];fix={e:value(*e) for e in es if set(e)<=old};
for v in (10,11):
    for i in (*C,12):e=tuple(sorted((i,v)));fix[e]=value(*e)
var={e:i for i,e in enumerate((e for e in es if e not in fix),1)};cs=[]
for k,b,W in [(4,True,V),(5,False,V),(3,True,range(13))]:
    for q in K(W,k):
        E=list(K(q,2));
        if all(fix.get(e,b)==b for e in E):cs.append((max(q),[(-1 if b else 1)*var[e] for e in E if e not in fix]))
# Ask first whether any altered early word is possible, even without a finish.
for n in [13,19,24]:
    kept=[c for top,c in cs if top<n];possible=[]
    with Solver(name='cadical195',bootstrap_with=kept) as s:
        assert s.solve()
        for i in A:
            if i in C:continue
            for b in (False,True):
                y=b^(value(i,10)^value(i,11))^True
                if s.solve(assumptions=[var[i,10]*(1 if b else -1),var[i,11]*(1 if y else -1)]):possible.append(i);break
    print(n,'can differ at',possible,flush=True)
