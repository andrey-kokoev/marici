"""One replayable reader for segment comparisons. It takes no target or source label."""
import json
from pathlib import Path
FILE=Path(__file__).with_name('no_left_segment_tree.json')

def certify(groups,features,masks,build):
    if build:
        from pysat.examples.rc2 import RC2
        from pysat.formula import WCNF
        from functools import lru_cache
        w=WCNF()
        for d in sorted(masks):w.append([i+1 for i in range(len(features)) if d&(1<<i)])
        for i in range(len(features)):w.append([-(i+1)],weight=1)
        with RC2(w) as s:m=set(s.compute())
        ids=[i for i in range(len(features)) if i+1 in m];print('Minimum selected:',[features[i] for i in ids],flush=True)
        pts=[(tuple(key[i] for i in ids)+tag,val) for tag,gs in groups.items() for val,ss in enumerate(gs) for key in sorted(ss)];p,n=[sum(1<<i for i,(_,v) in enumerate(pts) if v==b) for b in (1,0)];tests=[]
        for j in range(len(ids)+5):
            for z in sorted({r[j] for r,_ in pts}):tests.append((j,z,sum(1<<i for i,(r,_) in enumerate(pts) if r[j]==z)))
        # Greedy tree: split on the comparison that removes the most mixed pairs.
        def grow(S):
            a=(S&p).bit_count();b=(S&n).bit_count()
            if not a or not b:return int(not b)
            def impurity(mask):
                u=(mask&p).bit_count();v=(mask&n).bit_count();return u*v/max(1,u+v)
            j,z,m=min((t for t in tests if S&t[2] and S&~t[2]),key=lambda t:impurity(S&t[2])+impurity(S&~t[2]));return [j,z,grow(S&m),grow(S&~m)]
        tree=grow(n|p);FILE.write_text(json.dumps({'features':[features[i] for i in ids],'tree':tree},separators=(',',':'))+'\n')
    r=json.loads(FILE.read_text());ids=[features.index(tuple(f)) for f in r['features']];assert all(any(d&(1<<i) for i in ids) for d in masks)
    for tag,gs in groups.items():
        for val,ss in enumerate(gs):
            for key in ss:
                x=tuple(key[i] for i in ids)+tag;node=r['tree']
                while isinstance(node,list):j,z,yes,no=node;node=yes if x[j]==z else no
                assert node==val
    def leaves(t):return leaves(t[2])+leaves(t[3]) if isinstance(t,list) else 1
    print('Replayed',len(ids),'segment comparisons and five cut tests;',leaves(r['tree']),'leaves.')
