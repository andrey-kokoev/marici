"""Exactly 3 parents: test degree pruning, pair exclusions and actual extensions."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import csv

def run():
    level={0:[0]};rows=[]
    for n in range(1,9):
        nxt={};hist=Counter();full=(1<<n)-1
        for m,old in level.items():
            for s in old:
                ext=[t|1<<(n-1) for t in old if not t&s]
                if any(t.bit_count()>3 for t in ext):continue
                mask=m|(s<<((n-1)*(n-2)//2));ind=old+ext;nxt[mask]=ind
                maxes=[t for t in ind if t.bit_count()==3]
                if not maxes:continue
                if any(all(t&u for u in maxes) for t in ind):hist['extendible']+=1;continue
                adj=[0]*n
                for j in range(n):
                    for i in range(j):
                        if mask>>(j*(j-1)//2+i)&1:adj[i]|=1<<j;adj[j]|=1<<i
                bad=sum(1<<i for i in range(n) if adj[i].bit_count()==3)
                mixed=len(set(v.bit_count() for v in adj))>1
                def misses(excluded):return any(not (t&~excluded) for t in maxes)
                if misses(bad):kind='degree'
                else:
                    while True:
                        prev=(bad,tuple(adj))
                        for i in range(n):
                            if misses(bad|adj[i]):bad|=1<<i
                        if misses(bad):break
                        for i,j in combinations(range(n),2):
                            if ((1<<i|1<<j)&bad) or adj[i]>>j&1:continue
                            if misses(bad|adj[i]|adj[j]):adj[i]|=1<<j;adj[j]|=1<<i
                        if (bad,tuple(adj))==prev:break
                    kind='closure' if misses(bad) else 'unresolved'
                hist[kind]+=1
                if mixed:hist['mixed_'+kind]+=1
        level=nxt
        if n>=3:
            row=[n]+[hist[k] for k in ('extendible','degree','closure','unresolved','mixed_degree','mixed_closure','mixed_unresolved')];rows.append(row);print(row)
    return rows
if __name__=='__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('n extendible degree closure unresolved mixed_degree mixed_closure mixed_unresolved'.split());w.writerows(run())
