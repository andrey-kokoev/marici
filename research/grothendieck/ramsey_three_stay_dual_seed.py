"""All-orders uniqueness proof for the dual replacement readout. Symbolic cap
expansion proves two short recurrences and a fixed seed determinant. No
order-specific matrix in the unbounded part of the proof.
"""
from itertools import product
from ramsey_three_stay_replacement_readout import (Z,unit,const,add,shift,sc,sub,mul,falling,ops,polprod)


def key(a,t):return tuple(sorted(a.items())),tuple(sorted(t.items()))


def row(x):
    # All affine exponents here have nonnegative slopes. An input that varies
    # starts >=6, so neither truncation nor the zero-weight test switches inside a cell.
    out={}
    for (l,*es),coef in ops().items():
        if any(a.get(Z,0)<e or (not u and shift(a,-e)) for a,e,u in zip(x,es,l)):continue
        ys=[add(*(shift(a,-e) for a,e,u in zip(x,es,l) if u==s)) for s in (1,2,3)]
        g=sc(polprod(*(falling(a,e) for a,e in zip(x,es))),(-1)**sum(es))
        for j,v in coef.items():
            y=[shift(a,h-1) for a,h in zip(ys,j)]
            if any(a.get(Z,0)<0 for a in y):continue
            k=key(y[0],add(y[0],y[1]));out[k]=add(out.get(k,{}),sc(g,v))
    return {k:v for k,v in out.items() if v}


def seedkeys(d):return [key(const(a),const(t)) for a,t in ((1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4))]+[key(const(a),d) for a in (1,2,3)]


def det(a):
    a=[r.copy() for r in a];sgn=last=1
    for i in range(len(a)-1):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return 0
        if j!=i:a[i],a[j]=a[j],a[i];sgn=-sgn
        v=a[i][i]
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k],rem=divmod(a[j][k]*v-a[j][i]*a[i][k],last);assert not rem
        last=v
    return sgn*a[-1][-1]


def seed():
    d=shift({unit[0]:1},12);cols=seedkeys(d)+[key(const(4),const(4))];rows=[]
    for a in range(3):
        for t in range(a,5):
            r=row([const(a),const(t-a),shift(d,-t)]);r.pop(key(d,d),None)
            assert r.pop(key(const(4),d),{})==r.get(cols[-1],{})
            assert r.keys()<=set(cols);rows.append([r.get(k,{}) for k in cols])
    degree=sum(max((i[0] for c in r for i in c),default=0) for r in rows)
    seq=[]
    for h in range(degree+1):
        seq.append(det([[sum(v*h**i[0] for i,v in c.items()) for c in r] for r in rows]))
        D=h+12;assert seq[-1]==-240*D**3*(D-1)*(D+1)
    assert degree>=5   # equality at degree+1 points proves the determinant identity
    ds=[]
    while seq:ds.append(seq[0]);seq=[b-a for a,b in zip(seq,seq[1:])]
    assert ds[0] and all(v*ds[0]>=0 for v in ds),ds
    print('seed determinant degree bound, forward differences at d=12:',degree,[int(v) for v in ds])


def recurrences():
    count=0
    for i in product(range(7),repeat=3):
        a,b,c=i;t=a+b
        if c==0 or b+c<2 or (a<3 and t<4):continue
        x=[add(const(v),{unit[s]:1} if v==6 else {}) for s,v in enumerate(i)];A,B,C=x;T=add(A,B);d=add(T,C);r=row(x)
        def remove(p,q,v):
            k=key(p,q);r[k]=sub(r.get(k,{}),v)
        if a<3:
            h=2 if not a else 1
            remove(const(1),T,shift(sc(T,2),[0,-1,-4][a]));remove(const(2),T,shift(sc(T,-1),[0,1,3][a]));remove(T,T,const(-h));remove(T,d,const(-h))
        else:
            remove(A,T,const(1));remove(A,d,const(-1));remove(T,T,const(-1));remove(T,d,const(-1))
            for p,q,v in ((const(3),shift(A,2),1),(A,shift(A,1),2),(A,shift(A,2),-1),(shift(A,1),shift(A,1),-2),(shift(A,1),shift(A,2),1)):remove(p,q,sc(C,v))
        fixed=set(seedkeys(d))|{key(d,d)}
        rem={k:v for k,v in r.items() if v and k not in fixed and not (a>=3 and k[0] in (key(const(1),{})[0],key(const(2),{})[0]))}
        assert not rem,(i,rem);count+=1
    print('symbolic recurrence cells:',count)

if __name__=='__main__':seed();recurrences()
