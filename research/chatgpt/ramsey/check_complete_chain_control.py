"""Integration control, NOT a uniform forward construction. Target-specific
reference writers generate abstract charts. One embedding reader recovers each
chart from the live links, mark and centre tag, not a saved predecessor."""
from itertools import permutations
from random import Random
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band,lift


def recover(g,chart,mark,tag,chart_tag):
    order=list(dict.fromkeys([*mark[0],*([chart_tag] if chart_tag is not None else []),*range(len(chart))]))
    forced=dict(zip(*mark))
    if chart_tag is not None:forced[chart_tag]=tag
    def fit(f):
        if len(f)==len(order):yield f;return
        i=order[len(f)]
        for v in ([forced[i]] if i in forced else g):
            if v not in f.values() and len(g[v])==len(chart[i]) and all((k in chart[i])==(w in g[v]) for k,w in f.items()):
                yield from fit({**f,i:v})
    f,=fit({});return f


def audit():
    pent,_=two_arm_step(initial_pair());rng=Random(314)
    for a in range(5):
        for h in pent[a]:
            m=a,h;eight,_,_=shared_square(pent,m);earlier=set(range(5));o,=[v for v,r in enumerate(eight) if v not in earlier and not r&earlier]
            frame=select_band(eight,m,earlier);host,_=lift(eight,frame,(3,5));charts=[pent,eight,host]
            ids=list(range(13));rng.shuffle(ids);live_mark=tuple(ids[i] for i in m)
            def place(k,f):return {f[i]:{f[j] for j in r} for i,r in enumerate(charts[k])}
            g=place(0,dict(enumerate(ids)));tag=None;seen={};visits=[]
            def observe(k):
                f=recover(g,charts[k],(m,live_mark),tag,o if k else None)
                records=(tag,live_mark,tuple(sorted(f.items())),frozenset((v,w,w in r) for v,r in g.items() for w in g if w!=v))
                assert seen.setdefault(k,records)==records;visits.append(k);return f
            observe(0);k=0
            for dest in [1,2,1,0]*2:
                f=recover(g,charts[k],(m,live_mark),tag,o if k else None)
                if dest>k:
                    # Stable fresh names only; their order does not select links.
                    f.update({i:ids[i] for i in range(len(charts[k]),len(charts[dest]))});g=place(dest,f)
                else:
                    keep={f[i] for i in range(len(charts[dest]))};g={v:r&keep for v,r in g.items() if v in keep}
                tag=f[o] if dest else None;k=dest;observe(k)
            assert [visits.count(i) for i in range(3)]==[3,4,2]
    print('10 marks: full chain twice; 20/56/156 ordered signs, mark, tag and unique chart correspondence agree')

if __name__=='__main__':audit()
