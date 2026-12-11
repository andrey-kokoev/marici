"""Way 3: retain the relation between the two directed folds in addition to the local pattern."""
import z3 as z
from ramsey_signed_square_plateau_smt import T,cell,pairs,signature

def folds(f,a,b,c,d):return f(f(a,b),f(c,d)),f(f(a,c),f(b,d))

def panel(k):
    h=[*range(-k,0),*range(1,k+1)];r=h[::-1];out={}
    for i in range(len(r)-1):
        for j in range(len(h)-1):
            v=[T(a,b) for a in r[i:i+2] for b in h[j:j+2]];u,w=folds(T,*v)
            sig=signature(v)+((u>0)==(w>0),abs(u)==abs(w));out.setdefault(sig,(r[i:i+2],h[j:j+2],v,(u,w)))
    return out

if __name__=='__main__':
    p=set();history=[]
    for k in range(1,17):
        now=panel(k);fresh=set(now)-p
        if fresh:history.append((k,now));print('new at',k,'total',len(now),'example',now[min(fresh)],flush=True)
        assert p<=set(now);p=set(now)
    x,y=z.Ints('x y');s=z.Solver();s.set(timeout=75000);s.add(x!=0,y!=0)
    def f(a,b):
        t=z.FreshInt('v');s.add(t==cell(a,b));return t
    u=z.If(x==1,-1,x-1);w=z.If(y==-1,1,y+1)
    v=[f(a,b) for a in (x,u) for b in (y,w)];a,b=folds(f,*v)
    bits=[c>0 for c in v]+[z.Or(v[i]==v[j],v[i]==-v[j]) for i,j in pairs]+[(a>0)==(b>0),z.Or(a==b,a==-b)]
    for pat in sorted(p):s.add(z.Or(*[z.Not(bit) if val else bit for bit,val in zip(bits,pat)]))
    result=s.check();print('unbounded exclusion at',history[-1][0],result,flush=True);assert result==z.unsat
