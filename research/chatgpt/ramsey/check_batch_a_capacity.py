"""Exact [4,5] extension capacities per next row, with one witness each.
Usage: python check_batch_a_capacity.py <catalog_marked_embeddings binary>
Host ID = twice the zero-based graph6 line index + complement bit.
"""
from check_mate_batch_symmetry import A
from pathlib import Path
import subprocess,sys
from itertools import combinations
from collections import Counter

def hosts(path):
    for line in path.read_text().splitlines():
        b=[ord(x)-63 for x in line];assert b[0]==42;g=[0]*42;k=0
        for j in range(1,42):
            for i in range(j):
                if b[1+k//6]>>(5-k%6)&1:g[i]|=1<<j;g[j]|=1<<i
                k+=1
        yield g;yield [((1<<42)-1)^v^(1<<i) for i,v in enumerate(g)]

def capacity(base,exe):
    path=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6';G=list(hosts(path));s=' '.join(str(sum(1<<v for v in r)) for r in base);res=subprocess.run([exe,str(path)],input=s,text=True,capture_output=True,check=True);best={};seen=0
    for line in res.stdout.splitlines():
        ix,*mp=map(int,line.split());seen+=1;g=G[ix];outside=set(range(42))-set(mp)
        assert all(bool(g[mp[i]]>>mp[j]&1)==(j in base[i]) for i,j in combinations(range(len(mp)),2))
        def add(v,S): # Host already excludes second fives. Exclude first fours through v.
            n=[w for w in S if g[v]>>w&1];return not any(g[i]>>j&g[i]>>k&g[j]>>k&1 for i,j,k in combinations(n,3))
        cand=sorted(v for v in outside if add(v,mp));roles={v:sum(((g[v]>>w)&1)<<i for i,w in enumerate(mp)) for v in cand}
        def extend(extra,rem):
            size=len(mp)+len(extra)
            for v in extra:
                t=roles[v]
                if t not in best or size>best[t][0]:best[t]=(size,ix,mp,extra)
            for pos,v in enumerate(rem):
                if add(v,mp+extra):extend(extra+[v],rem[pos+1:])
        extend([],cand)
    print('embeddings',seen,'rows by capacity',sorted(Counter(k[0] for k in best.values()).items()));return best
if __name__=='__main__':
    best=capacity(A,sys.argv[1]);print('row mask, maximum order:');print(sorted((t,w[0]) for t,w in best.items()));print('largest witness (size,host,map,extra):',max(best.values()))
