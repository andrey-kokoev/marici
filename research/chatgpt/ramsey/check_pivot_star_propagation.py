"""Diagnostic: transport assigned links through overlapping old vertex neighborhoods.
Local projections are exhaustively computed, so this tests an inference, not a builder.
"""
from itertools import combinations
from check_frontier_pivot_saturation import prefix,frontier_row,bits,saturate,row_masks


def star_pools(g):
    V=set(range(len(g)));pools={}
    for i in V:
        for red in (False,True):
            ns=sorted(g[i] if red else V-g[i]-{i});mask=sum(1<<j for j in ns)
            tests={j:[] for j in ns}
            for k,col in ((2 if red else 3,True),(4 if red else 3,False)):
                for q in combinations(ns,k):
                    if all((b in g[a])==col for a,b in combinations(q,2)):
                        tests[q[-1]].append((sum(1<<j for j in q),col))
            opts=[0]
            for j in ns:
                opts=[t for s in opts for t in (s,s|1<<j) if all((t&q!=q if c else bool(t&q)) for q,c in tests[j])]
            pools[i,red]=(mask,opts)
    return pools


def propagate(g,red=0,blue=0):
    pools=star_pools(g);rounds=[]
    while True:
        R=B=0
        for i in range(len(g)):
            for col in (True,False):
                m,opts=pools[i,col];opts=[x for x in opts if (x&red&m)==(red&m) and not x&blue]
                if not opts:
                    if col:B|=1<<i
                    else:R|=1<<i
                elif (red if col else blue)>>i&1:
                    # The matching star is active: transport all common values back to the row.
                    same=m;union=0
                    for x in opts:same&=x;union|=x
                    R|=same;B|=m^union
        rounds.append((sorted(bits(R&~red)),sorted(bits(B&~blue))))
        if (R|red)&(B|blue):return 'conflict',rounds
        if not (R&~red or B&~blue):return (red,blue),rounds
        red|=R;blue|=B

if __name__=='__main__':
    g=prefix(17);r,_=frontier_row(g,set(range(5)),set(range(8)),(4,4),(4,5));g.append(r)
    for i in r:g[i].add(19)
    successes=failures=0
    for triple,opposite in saturate(g,18,19):
        h=[s.copy() for s in g]
        for row in triple:
            v=len(h);h.append(set(bits(row)))
            for w in bits(row):h[w].add(v)
        result,rounds=propagate(h);audit=row_masks(h)
        if result=='conflict':
            assert not audit;failures+=1
        else:
            R,B=result;assert not R&B and R|B==(1<<len(h))-1 and audit==[R];successes+=1
        print(opposite,len(audit),result,rounds)
    assert (successes,failures)==(1,10)
