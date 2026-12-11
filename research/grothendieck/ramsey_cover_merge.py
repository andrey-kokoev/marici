"""Exact finite-horizon quotient for arrow totals with cover budget four."""
from collections import Counter,defaultdict
import json
from pathlib import Path
from ramsey_reachable_word_basis import code,delete,aut,grade


def transfer():
    D=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());G={8:list(map(tuple,D['parent_adjacency'])),9:list(map(tuple,D['child_adjacency']))}
    G[7]=sorted({code(delete(g,i)) for g in G[8] for i in range(8)});G={n:[g for g in gs if n-grade(g)<=4] for n,gs in G.items()};idx={g:i for i,g in enumerate(G[7])};T={n:[Counter() for _ in G[n]] for n in (7,8)}
    for j,g in enumerate(G[8]):
        for h,z in Counter(code(delete(g,i)) for i in range(8)).items():
            q,r=divmod(z*aut(h),aut(g));assert not r;T[7][idx[h]][j]=q
    i8={g:i for i,g in enumerate(G[8])};i9={g:i for i,g in enumerate(G[9])}
    for i,j,w in D['entries_parent_child_weight']:
        g=tuple(D['parent_adjacency'][i]);h=tuple(D['child_adjacency'][j]);
        if h in i9:T[8][i8[g]][i9[h]]=w
    return G,T


def refine(n,G,T,child):
    rows=[]
    for g,row in zip(G[n],T[n]):
        out=Counter()
        for j,w in row.items():out[child[j]]+=w
        rows.append((n-grade(g),tuple(sorted(out.items()))))
    unique=sorted(set(rows));ids={s:i for i,s in enumerate(unique)}
    return [ids[s] for s in rows],unique

def next_signature(g):
    from ramsey_gain_antichain import independent
    sets=independent(g);a=grade(g);ms=[s for s in sets if s.bit_count()==a];k=len(g)-a
    i=sum(any(not s&t for t in ms) for s in sets);return k,i,len(sets)-i if k<4 else 0

def main():
    G,T=transfer();end=[9-grade(g) for g in G[9]];c8,u8=refine(8,G,T,end);c7,u7=refine(7,G,T,c8)
    for n,c in ((7,c7),(8,c8)):
        for k in range(5):
            inds=[i for i,g in enumerate(G[n]) if n-grade(g)==k];print(n,k,len(inds),len({c[i] for i in inds}))
    for j,(_,row) in enumerate(u7):
        ids=[i for i,s in enumerate(c7) if s==j];k=u7[j][0]
        if len(ids)>1:
            print('merge',k,[G[7][i] for i in ids[:2]],'8 classes',len(row),'arrows',sorted(set(u8[x][0] for x,w in row)));break
    sig9=[next_signature(g) for g in G[9]];s9=sorted(set(sig9));lookup={x:i for i,x in enumerate(s9)};c8long,u8long=refine(8,G,T,[lookup[x] for x in sig9]);
    for k in range(5):
        inds=[i for i,g in enumerate(G[8]) if 8-grade(g)==k];print('two-step',8,k,len(inds),len({c8long[i] for i in inds}))
    assert len(set(c7))==len(G[7]);assert len(set(c8long))==337
    from ramsey_gain_antichain import independent,extend
    pair=((160,80,224,208,42,21,14,13),(160,96,144,80,12,3,138,69))
    for g in pair:
        assert g in G[8];sets=independent(g);M,=[s for s in sets if s.bit_count()==grade(g)];good=[s for s in sets if not s&M];assert len(good)==12
        for s in good:
            h=extend(g,s);N,=[x for x in independent(h) if x.bit_count()==grade(h)];assert N==M|(1<<8) and next_signature(h)==(4,12,0)
    for k in (2,3,4):
        groups=defaultdict(list)
        for i,g in enumerate(G[8]):
            if 8-grade(g)==k:groups[c8[i]].append(g)
        for z,gs in groups.items():
            if len(gs)>1:
                g,h=gs[:2];i,j=G[8].index(g),G[8].index(h);p,q=[dict(u8long[c8long[b]][1]) for b in (i,j)];print('one-step',k,gs[:2],u8[z]);print('separator',next(((s9[d],p.get(d,0),q.get(d,0)) for d in sorted(set(p)|set(q)) if p.get(d,0)!=q.get(d,0)),None));break

if __name__=='__main__':main()
