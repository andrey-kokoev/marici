"""Compile level-1 threshold bits needed to update a level-2 terminal panel.
Only parent costs used for live-bit selection and evaluation. A finite terminal decoder
is calibrated/verified separately on the earlier exact named fibers.
"""
from ramsey_pseudoscalar_probes import parents,probe,panels


def trial(g):
    I,c,F=probe(g);tau=c[0];langs=set(F.values())
    m=next(m for m in panels(g,I) if len({m&x for x in langs})==len(langs))
    V=[v for i,v in enumerate(I) if m>>i&1];decode={f&m:f for f in langs}
    # c1(u) is c(u) or c(u)+1. Compile comparisons as constants or bit addresses.
    bits={};columns={};addr={}
    def gate(u,q):
        if c[u]>=q:return True
        if c[u]+1<q:return False
        col=sum(1<<i for i,s in enumerate(I) if c[u|s]>=q)
        if col in (0,(1<<len(I))-1):return bool(col)
        if col not in columns:columns[col]=len(columns)
        addr[u,q]=columns[col];return ('bit',columns[col])
    allow={t:gate(t,tau+2) for t in I}
    update={(t,v):(allow[v],gate(t|v,tau+3)) for t in I for v in V}
    for s in I:
        bits[s]=sum(1<<j for col,j in columns.items() if col>>I.index(s)&1)
    def ev(b,test):return test if isinstance(test,bool) else bool(b>>test[1]&1)
    def step(b,t):
        if not ev(b,allow[t]):return None
        return sum(1<<I.index(v) for v in V if all(ev(b,x) for x in update[t,v]))
    for s in I:
        for t in I:
            r=step(bits[s],t)
            if (s,t) not in F:assert r is None
            else:assert decode[r]==F[s,t]
    keys={tuple(F.get((s,t),-1) for t in I) for s in I}
    print('terminal',len(V),'live gates by q',{q:sum(j==q for _,j in addr) for q in [tau+2,tau+3]},'distinct bits',len(columns),'early states',len(set(bits.values())),'necessary early states',len(keys))
    if 1 in bits and 17 in bits:
        print('distinguishing gates',[(u,q) for (u,q),j in addr.items() if (bits[1]^bits[17])>>j&1][:8])

if __name__=='__main__':
    for g in parents():trial(g)
