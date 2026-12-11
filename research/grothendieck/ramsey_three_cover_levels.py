"""Three named additions: compare parent-only cover filters with direct row growth."""
from itertools import product, combinations
from collections import Counter
from ramsey_parent_kernel_probe import rows, extend


def parents():
    common=[(2,4),(3,4),(1,5),(2,5),(3,5)]
    for extra in [(1,4),(0,5)]:
        g=[0]*6
        for i,j in common+[extra]:g[i]|=1<<j;g[j]|=1<<i
        yield tuple(g)


def block(g):
    a,R=rows(g);full=(1<<len(g))-1
    # Minimum size of an old cover containing U. Compute from old covers only.
    covers=[full^s for s,_ in R]
    cost=[min(c.bit_count() for c in covers if c&u==u) for u in range(full+1)]
    tau=len(g)-a;pairs=list(combinations(range(3),2));out=Counter();veto=0
    for ss in product((s for s,gain in R if not gain),repeat=3):
        for mask in range(7): # mask 7 makes a triangle on the new labels
            ok=True
            for j,(i,k) in enumerate(pairs):
                s,t=ss[i],ss[k]
                if (s&t if mask>>j&1 else cost[s|t]<tau+2):ok=False;break
            if not ok:continue
            if not mask and cost[ss[0]|ss[1]|ss[2]]<tau+3:veto+=1;continue
            out[mask]+=1
    return out,veto


def replay(g):
    out=Counter();n=len(g)
    for s,a in rows(g)[1]:
        if a:continue
        for t,b in rows(extend(g,s))[1]:
            if b:continue
            for u,c in rows(extend(extend(g,s),t))[1]:
                if not c:out[((t>>n)&1)|(((u>>n)&3)<<1)]+=1
    return out


if __name__=='__main__':
    for g in parents():
        out,veto=block(g);assert out==replay(g)
        print('per named pattern',[out[m] for m in range(7)],'total',sum(out.values()),'triple-only veto',veto)
