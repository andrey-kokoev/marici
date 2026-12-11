"""Pattern-summed two-step spectra. Named extension multiplicity, fixed parent.
Root degree is degree of latest new label. Partition tests accumulate horizons 1 and 2.
"""
from collections import Counter
from ramsey_parent_kernel_probe import canonical,extend,edges


def data(g):
    I=[0]
    for i,row in enumerate(g):I += [s|(1<<i) for s in I if not s&row]
    a=max(s.bit_count() for s in I);M=[x for x in I if x.bit_count()==a];near=[x for x in I if x.bit_count()==a-1];full=(1<<len(I))-1
    avoid={x:sum(1<<j for j,t in enumerate(I) if not t&x) for x in I};D=[sum(1<<j for j,t in enumerate(I) if t.bit_count()==k) for k in range(a+1)]
    def union(xs):
        m=0
        for x in xs:m|=avoid[x]
        return m
    one=Counter();two=Counter();G=union(M)
    for s in I:
        i=int(any(not x&s for x in M));one[i,s.bit_count()]+=1
        # Negative new pair: avoid a maximum of the child. For a positive
        # pair the second support may not meet s; it cannot extend a maximum containing the first new label.
        base=0 if i else G
        gain=base|union(x for x in (M if i else near) if not s&x)
        for d,b in enumerate(D):
            for pos,dom,forced in [(0,b,gain),(1,b&avoid[s],base)]:
                gains=(dom&forced).bit_count();two[i,1,d+pos]+=gains;two[i,0,d+pos]+=dom.bit_count()-gains
    return I,a,one,two


def key(C,fn):
    z=Counter()
    for k,v in C.items():
        if v:z[fn(*k)]+=v
    return tuple(sorted(z.items()))


def main(nmax):
    levels=[()]
    for n in range(nmax+1):
        groups=[set() for _ in range(7)];nxt=set();witness={};deep=[]
        for g in levels:
            I,a,C,T=data(g);h=key(C,lambda i,d:i);hd=key(C,lambda i,d:(i,d));f=key(T,lambda i,j,d:i+j);path=key(T,lambda i,j,d:(i,j));fd=key(T,lambda i,j,d:(i+j,d));pd=key(T,lambda i,j,d:(i,j,d));keys=[(a,h),(a,hd),(a,h,f),(a,h,path),(a,hd,fd),(a,hd,pd),(a,sum(C.values()),sum(T.values()))]
            for zs,k in zip(groups,keys):zs.add(k)
            if keys[-2] in witness:deep.append((witness[keys[-2]],g))
            witness[keys[-2]]=g
            if n<nmax:nxt.update(canonical(extend(g,s)) for s in I)
        print(n,len(levels),'one grade/degree; two final/path/final-degree/path-degree; totals only',*[len(z) for z in groups],'deep ties',len(deep),flush=True)
        if deep:
            from ramsey_graded_twin_kernel import direct
            for g in deep[0]:
                I,a,one,two=data(g);third=Counter();targets=set()
                for s in I:
                    _,b,childone,childtwo=data(extend(g,s));targets.add((b,key(childone,lambda i,d:(i,d))))
                    for (i,j,d),v in childtwo.items():third[b+i+j]+=v
                ref=direct(g);agg=Counter()
                for (depth,mask,path),v in ref.items():
                    if depth==3:agg[a+path.count('1')]+=v
                assert agg==third
                print('tie witness',edges(g),'one',key(one,lambda i,d:i),'two',key(two,lambda i,j,d:i+j),'third',sorted(third.items()),'child profiles',len(targets),flush=True)
        levels=sorted(nxt)

if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 8)
