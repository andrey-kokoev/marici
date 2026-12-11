"""Unbounded joint square-pattern check. Run with uv run --with z3-solver python ..."""
from itertools import combinations
import z3 as z
from ramsey34_directed_readout_growth import T

pairs=list(combinations(range(4),2))
def signature(v):return tuple(x>0 for x in v)+tuple(abs(v[i])==abs(v[j]) for i,j in pairs)
def panel(k):
    h=[*range(-k,0),*range(1,k+1)];r=h[::-1]
    return {signature([T(i,j) for i in r[a:a+2] for j in h[b:b+2]]) for a in range(2*k-1) for b in range(2*k-1)}

def cell(x,y):
    A=z.If(x>=0,x,-x);B=z.If(y>=0,y,-y);p=z.If(x>0,x,y);m=z.If(x<0,-x,-y)
    return z.If(z.And(x==1,y==-1),-2,z.If(z.And(x<0,y<0),z.If(A==B,A+1,z.If(A<B,-A,B)),z.If(z.And(x>0,y>0),z.If(A==B,z.If(A==1,-1,-A-1),z.If(A>B,-A,-B)),z.If(p<=m,m-p+1,m-p))))

if __name__=='__main__':
    x,y=z.Ints('x y');u=z.If(x==1,-1,x-1);v=z.If(y==-1,1,y+1)
    cells=[cell(i,j) for i in (x,u) for j in (y,v)]
    # Check symbolic transcription against the original panel before unbounded query.
    for i in range(-7,8):
        for j in range(-7,8):
            if i*j:assert z.simplify(z.substitute(cells[0],(x,z.IntVal(i)),(y,z.IntVal(j)))).as_long()==T(i,j)
    bits=[c>0 for c in cells]+[z.Or(cells[i]==cells[j],cells[i]==-cells[j]) for i,j in pairs]
    for k in (3,4):
        pats=panel(k);s=z.Solver();s.add(x!=0,y!=0)
        for pat in sorted(pats):s.add(z.Or(*[z.Not(b) if val else b for b,val in zip(bits,pat)]))
        result=s.check();print(k,len(pats),result,s.model() if result==z.sat else '')
        assert result==(z.sat if k==3 else z.unsat)
