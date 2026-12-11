"""Two-stay counts by positions; verify finite cover charts against shape histories.
Usage: python ramsey_pair_crossing.py /tmp/ramsey-pair [--export]
"""
from collections import Counter
from itertools import combinations
import json,subprocess,sys
from pathlib import Path
from ramsey_reachable_word_basis import aut,grade,code,delete,order_counts_cached
from ramsey_gain_antichain import independent,extend


def call(exe,g,r,emit=False):
    out={};seen=set();cut=None
    for l in subprocess.check_output([exe,str(r),*map(str,g)]+(['--graphs'] if emit else []),text=True).splitlines():
        p=l.split()
        if p[0]=='cut':cut=tuple(map(int,p[1:]));continue
        if p[0]=='G':
            i,j,e,x=map(int,p[1:]);assert x not in seen;seen.add(x);word=''.join('S' if k in (i,j) else 'I' for k in range(r));n=len(g);graph=();old=0;u=''
            for z in range(n+r):
                s=(x>>(z*(z-1)//2))&((1<<z)-1);assert all(not (s>>v&1 and s&t) for v,t in enumerate(graph));graph=extend(graph,s)
                if z==n-1:assert graph==g;old=grade(g)
                if z>=n:
                    a=max(map(int.bit_count,independent(graph)));u+='S' if a==old else 'I';old=a
            F=tuple(t>>n for t in graph[n:]);assert r-max(map(int.bit_count,independent(F)))==e and word==u;continue
        i,j,*v=map(int,p);out[''.join('S' if k in (i,j) else 'I' for k in range(r))]=v
    if emit:assert len(seen)==sum(sum(z) for z in out.values())
    return out,cut


def direct_two(g):
    # Relative to an actual nine-label parent. No cover choice or graph catalogue at 10/11.
    I=independent(g);a=grade(g);top=[s for s in I if s.bit_count()==a];near=[s for s in I if s.bit_count()==a-1]
    D={s:sum(1<<i for i,t in enumerate(I) if not s&t) for s in I};U=0
    for m in top:U|=D[m]
    row=Counter()
    for i,s in enumerate(I):
        inc=(U>>i)&1;z=0 if inc else U
        for m in top if inc else near:
            if not m&s:z|=D[m]
        h=z.bit_count()+(0 if inc else (U&D[s]).bit_count());e='I' if inc else 'S';row[e]+=1;row[e+'I']+=h;row[e+'S']+=len(I)+D[s].bit_count()-h
    return row


def check(exe,export=False):
    root=Path(__file__).parent;data=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());G={8:list(map(tuple,data['parent_adjacency'])),9:list(map(tuple,data['child_adjacency']))}
    for n in (7,6,5):G[n]=sorted({code(delete(g,i)) for g in G[n+1] for i in range(n+1)})
    obj={};prefixes=('IISSS','IIISSS');ref=Counter()
    for n in (7,8,9):
        for g in G[n]:
            cnt=order_counts_cached(g);weight=aut(g);rows={u:v//weight for u,v in cnt.items() if u.startswith(prefixes)}
            for u,z in rows.items():ref[u]+=z
            if n==9 and rows:
                for tail,w in direct_two(g).items():
                    for u,z in rows.items():ref[u+tail]+=z*w
    for u in prefixes:
        parents=[(g,order_counts_cached(g).get(u,0)//aut(g)) for g in G[len(u)] if grade(g)==len(u)-3];parents=[(g,w) for g,w in parents if w];table={}
        for r in range(2,6):
            total=Counter();dist=[Counter() for _ in range(3)];cuts=[0,0]
            for g,w in parents:
                row,cut=call(exe,g,r)
                if r==3 and len(parents)==1:assert row==call(exe,g,r,True)[0]
                for word,v in row.items():
                    total[word]+=sum(v)*w
                    for d in range(3):dist[d][word]+=v[d]*w
                for t in range(2):cuts[t]+=cut[t]
            for i,j in combinations(range(r),2):
                word=''.join('S' if k in (i,j) else 'I' for k in range(r));assert total[word]==ref[u+word],(u,word,total[word],ref[u+word]);table[word]=[d[word] for d in dist]
            print(u,len(parents),r,'all positions checked; example:',word,table[word],'cut paths/states',cuts,flush=True)
        obj[u]=table
    # Compare the past-only power sums to independently counted order 9/10/11 tails.
    profiles=json.loads((root/'ramsey_pair_crossing_tails.json').read_text())
    for key,terms in profiles.items():
        u,a,b=key.split(':');v=u+'I'*int(a)+'S'+'I'*int(b)+'S'
        for c in range(12-len(v)):assert sum(w*int(d)**c for d,w in terms.items())==ref[v+'I'*c]
    toy,_=call(exe,(0,),4,True);assert toy==call(exe,(0,),4)[0] and sum(v[2] for v in toy.values())>0
    # A joint-pair witness: C5 followed by two disjoint edges, no edges to old G.
    # Each endpoint occurs in some exception pair; the two endpoints of the same edge never suffice.
    edges=[{0,1},{2,3}];pairs=[set(p) for p in combinations(range(4),2) if all(set(p)&e for e in edges)]
    assert len(pairs)==4 and set.union(*pairs)==set(range(4)) and {0,1} not in pairs
    path=root/'ramsey_pair_crossing_checks.json'
    if export:path.write_text(json.dumps(obj,indent=2)+'\n')
    else:assert obj==json.loads(path.read_text())

if __name__=='__main__':check(sys.argv[1],'--export' in sys.argv)
