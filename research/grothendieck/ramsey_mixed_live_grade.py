"""Bound the remaining number of required hits in each forbidden box before storing a state.
Uses only unary domains, never looks up a completed assignment. Verification expands tables separately.
"""
from collections import Counter,defaultdict
from ramsey_mixed_rectangle_kernel import parents,compile_state,direct,links


def trim(dom,boxes,dominance):
    while all(dom):
        keep=set();new=list(dom)
        for box in boxes:
            eff=tuple(d&b for d,b in zip(dom,box))
            if not all(eff):continue # even maximum possible grade falls short
            live=[i for i,(d,b) in enumerate(zip(dom,eff)) if b!=d]
            if not live:return None # minimum grade already reaches forbidden level
            if len(live)==1:
                i=live[0];new[i]&=~eff[i]
            else:keep.add(eff)
        if new!=list(dom):dom=tuple(new);boxes=keep;continue
        # Inclusive violation boxes: a smaller box adds no prohibition.
        return dom,tuple(sorted(b for b in keep if not dominance or not any(b!=c and all(x&y==x for x,y in zip(b,c)) for c in keep)))
    return None


def audit(g,q,order,dominance=True):
    I,raw=compile_state(g,q);A=(1<<len(I))-1
    start=trim((A,)*len(q),[tuple(b if j>>i&1 else A for i in order) for j,b in raw],dominance);layers={start:1};tabs=[];size=[];baseline={raw}
    for i in order:
        size.append((len(baseline),len(layers)));baseline={v for st in baseline for v in links(st,i,len(I))};nxt=Counter();tab={}
        for st,w in layers.items():
            d,boxes=st;T=defaultdict(list)
            for z in range(len(I)):
                if not d[0]>>z&1:continue
                v=trim(d[1:],[b[1:] for b in boxes if b[0]>>z&1],dominance);
                if v is not None:T[v].append(z);nxt[v]+=w
            tab[st]=T
        tabs.append(tab);layers=nxt
    out=set();word=[0]*len(q)
    def expand(i,st):
        if i==len(q):out.add(tuple(word));return
        for v,Z in tabs[i][st].items():
            for z in Z:word[order[i]]=I[z];expand(i+1,v)
    expand(0,start);assert len(out)==sum(layers.values()) and out==direct(g,q)
    return size,len(out)

if __name__=='__main__':
    for g in parents():
        for o in [(0,1,2,3),(0,2,1,3)]:
            for dominance in (False,True):print(o,dominance,audit(g,(2,1,0,0),o,dominance),flush=True)
