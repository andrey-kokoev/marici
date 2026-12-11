"""Where must the 27->28 write change for order 33? Pin the old 27.
Test the batch word of vertex 27 and its omissions from inherited contacts.
No cost bound or special contacts on the five later vertices."""
from check_minimum_release_batches import problem,run,K
from pysat.card import CardEnc
from itertools import chain
from time import monotonic

def setup(n=33):
    g0=run((3,5),False);g=[r&set(range(27)) for r in g0[:27]];s,v=problem(g,n-27);hi=max(v.values());F=set.intersection(*g[24:]);U=set.union(*g[24:])&set(range(24));print('F',sorted(F),'old union',sorted(U),flush=True)
    # Order only the indistinguishable future rows, never the proposed write.
    for j in range(28,n-1):
        eq=None
        for i in [24,25,26,12,8]+[k for k in range(24) if k not in (12,8)]:
            a,b=v[i,j],v[i,j+1];pre=[] if eq is None else [-eq];s.add_clause(pre+[-a,b]);hi+=1;s.add_clause(pre+[a,b,hi]);s.add_clause(pre+[-a,-b,hi]);eq=hi
    return g,s,v,hi
if __name__=='__main__':
    g,s,v,hi=setup();old=set(range(24));bounds=[]
    for k in range(25):
        hi+=1;flag=hi;c=CardEnc.atmost([-v[i,27] for i in old],k,top_id=flag);hi=max(flag,c.nv);s.append_formula([[-flag]+q for q in c.clauses]);bounds.append(flag)
    with s:
        for word in [set(q) for k in range(4) for q in K((24,25,26),k)]:
            a=[v[i,27]*(1 if i in word else -1) for i in (24,25,26)];t=monotonic();
            if not s.solve(assumptions=a):print('batch',sorted(word),'impossible',round(monotonic()-t,2),flush=True);continue
            for k,flag in enumerate(bounds):
                if s.solve(assumptions=a+[flag]):break
            m=set(s.get_model());print('batch',sorted(word),'min old omissions',k,'omit',sorted(i for i in old if v[i,27] not in m),'time',round(monotonic()-t,2),flush=True)
