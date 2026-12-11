"""Enumerate sign tests, allowing any Boolean function for each missing top sign."""
from itertools import combinations
from pysat.solvers import Solver
from check_no_left_top_signs import data,name,pivot


def audit():
    rows=data();n=len(rows);ids={};cs=[]
    def var(key):return ids.setdefault(key,len(ids)+1)
    for i,(ns,t) in enumerate(rows):
        for e,z in t.items():
            if z:cs.append([var((i,e))*(1 if z==1 else -1)])
        for q in combinations(ns,4):
            vs=[var((i,e)) for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-x for x in vs]))
    pairs=list(combinations(range(n),2));same=[]
    for i,j in pairs:
        h=var(('tie',i,j));same.append(h);a,b=rows[i][1],rows[j][1]
        for e in a.keys()&b.keys():
            if e[1]<15 or a[e] or b[e]:continue
            x,y=var((i,e)),var((j,e));cs.extend(([-h,x,-y],[-h,-x,y]))
    tests={}
    for e in sorted(set.intersection(*(set(t) for _,t in rows))):
        if e==pivot or e[1]>=15:continue
        mask=sum(1<<k for k,(i,j) in enumerate(pairs) if rows[i][1][e]!=rows[j][1][e]);
        if mask:tests.setdefault(mask,[]).append(e)
    cache={}
    with Solver(name='g4',bootstrap_with=cs) as s:
        for size in range(5):
            wins=[]
            for z in combinations(tests,size):
                mask=0
                for x in z:mask|=x
                if mask not in cache:cache[mask]=s.solve(assumptions=[h for k,h in enumerate(same) if not (mask>>k)&1])
                if cache[mask]:wins.append(z)
            print(size,len(wins),'winning combinations of sign partitions')
            if wins:
                for z in wins:print(' / '.join(','.join(name(e) for e in tests[x]) for x in z))
                break
    return tests,wins

def star(build=False):
    import json
    from pathlib import Path
    path=Path(__file__).with_name('no_left_top_star.json');rows=data();keys=[(1,j) for j in (10,11,14)]
    pattern=lambda t:''.join('+' if t[e]==1 else '-' for e in keys)
    ids={};cs=[];missing=set()
    for ns,t in rows:
        p=pattern(t)
        for q in combinations(ns,4):
            es=[e for e in combinations(q,2) if e!=pivot]
            for val,s in ((1,1),(2,-1)):
                if any(t[e]==val for e in es):continue
                zs=[(name(e),p) for e in es if not t[e]];missing.update(zs)
                cs.append([s*ids.setdefault(z,len(ids)+1) for z in zs])
    if build:
        with Solver(name='g4',bootstrap_with=cs) as s:
            assert s.solve();m=set(s.get_model());rule={p:sorted(e for (e,k),v in ids.items() if k==p and v in m) for p in {pattern(t) for _,t in rows}}
        path.write_text(json.dumps(rule,sort_keys=True,indent=1)+'\n')
    rule=json.loads(path.read_text())
    for ns,t in rows:
        pos=rule[pattern(t)];out={e:v or (1 if name(e) in pos else 2) for e,v in t.items() if e!=pivot}
        for q in combinations(ns,4):assert {out[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    print('Q star verified; observed input patterns:',sorted(rule))

if __name__=='__main__':
    import sys
    if '--audit' in sys.argv:audit()
    star('--build' in sys.argv)
