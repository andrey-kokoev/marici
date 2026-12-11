"""Screen 17-member cores by packings of pairwise disjoint missed-five lists."""
from itertools import combinations
from collections import Counter
from urllib.request import urlopen
import json
from pathlib import Path


def test(code):
    n=ord(code[0])-63; bits=((ord(c)-63)>>k&1 for c in code[1:] for k in range(5,-1,-1));adj=[0]*n
    for j in range(n):
        for i in range(j):
            if next(bits): adj[i]|=1<<j;adj[j]|=1<<i
    ss=[0]
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    S=[s for s in ss if all(s>>i&1 or s&a for i,a in enumerate(adj))]
    groups=[[q for q in ss if q.bit_count()==k] for k in (5,4,3)]
    masks=[[sum(1<<i for i,q in enumerate(g) if not q&s) for s in S] for g in groups];f,b,t=masks
    compatible=[sum(1<<j for j,y in enumerate(f) if not x&y) for x in f];c=Counter(); participants=set()
    witness=[]
    def pack(ids,opts):
        if len(ids)==4:
            c['pack']+=1;participants.update(ids)
            if any(b[i]&b[j]&b[k] for i,j,k in combinations(ids,3)):return
            c['after4']+=1
            if t[ids[0]]&t[ids[1]]&t[ids[2]]&t[ids[3]]:return
            c['exact']+=1
            if not witness:witness.extend(tuple(v for v in range(n) if S[i]>>v&1) for i in ids)
            return
        while opts:
            bit=opts&-opts;i=bit.bit_length()-1;pack(ids+(i,),opts&compatible[i]);opts-=bit
    pack((),(1<<len(S))-1)
    return len(groups[0]),len(S),c['pack'],len(participants),c['after4'],c['exact'],witness

if __name__=='__main__':
    known=json.loads((Path(__file__).resolve().parents[2]/'voevodsky/results/ramsey_37_root_glue.json').read_text())['core_g6']
    with urlopen('https://users.cecs.anu.edu.au/~bdm/data/r36_17.g6',timeout=15) as f:
        for i,b in enumerate(f,1):
            code=b.strip().decode();print(i,code==known,*test(code))
