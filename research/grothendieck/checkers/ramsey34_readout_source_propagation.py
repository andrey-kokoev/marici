"""Recover the key coloring by source-only local deductions; no reference coloring."""
from itertools import combinations,product
from ramsey34_directed_readout_growth import T,key

def constraints(h):
    rules=[]
    def add(label,occ,pred):
        ks=tuple(sorted(set(occ))); idx=[ks.index(k) for k in occ]
        rules.append((label,ks,[a for a in product((0,1),repeat=len(ks)) if pred(sum(a[i] for i in idx))]))
    for v in h:
        add(('degree',v),[key(v,w) for w in h if w!=v],lambda d:len(h)-6<=d<=3)
    for n in (3,4):
        for q in combinations(h,n):add(q,[key(*e) for e in combinations(q,2)],lambda d:d<3 if n==3 else d>0)
    return rules

def propagate(rules,init,log):
    d=dict(init)
    while True:
        start=len(d)
        for label,ks,opts in rules:
            live=[a for a in opts if all(k not in d or d[k]==v for k,v in zip(ks,a))]
            if not live:return None,label
            for k,vs in zip(ks,zip(*live)):
                if k not in d and len(set(vs))==1:
                    d[k]=vs[0];log.append((k,vs[0],label))
        if len(d)==start:return d,None

def contradiction(rules,init,depth):
    d,why=propagate(rules,init,[])
    if d is None:return ('conflict',why)
    if depth:
        for k in sorted({k for _,ks,_ in rules for k in ks}-d.keys()):
            a=contradiction(rules,d|{k:0},depth-1)
            if a is not None:
                b=contradiction(rules,d|{k:1},depth-1)
                if b is not None:return ('split',k,a,b)
    return None

def recover(h):
    rules=constraints(h);log=[];d,_=propagate(rules,{},log); keys=sorted({k for _,ks,_ in rules for k in ks})
    if d is None:return None,log
    while len(d)<len(keys):
        for depth,k in product(range(2),keys):
            if k in d:continue
            for b in (0,1):
                proof=contradiction(rules,d|{k:b},depth)
                if proof is not None:
                    log.append((k,1-b,('trial',b,proof)));d,why=propagate(rules,d|{k:1-b},log);break
            else:continue
            break
        else:break
        if d is None:break
    return d,log

if __name__=='__main__':
    h=[1,-1];pending=[]
    while True:
        d,log=recover(h);print('stage',len(h),'forced',None if d is None else len(d))
        if d is None:break
        if len(d)==len({key(*e) for e in combinations(h,2)}):
            for size,bad in ((3,1),(4,0)):
                assert all(any(d[key(*e)]!=bad for e in combinations(q,2)) for q in combinations(h,size))
            print('headers',h);print(*log,sep='\n');print('red',sorted(k for k in d if d[k]))
        for x in h:
            for y in h[1:2]+h[:1]+h[2:]:
                z=T(x,y)
                if z not in h and z not in pending:pending.append(z)
        h.append(pending.pop(0))
