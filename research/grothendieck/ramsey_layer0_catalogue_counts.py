"""Sum labeled counts over complete McKay graph6 files (not one count per line).
Cache downloads outside repository. Run with uv run --with igraph python ..."""
import gzip,sys,tempfile,urllib.request
from pathlib import Path
from math import factorial
from collections import Counter
from functools import lru_cache
import igraph as ig
BASE='https://users.cecs.anu.edu.au/~bdm/data/'
DATA=Path(__file__).resolve().parents[1]/'chatgpt/ramsey'
@lru_cache(None)
def lut(n):
    pairs=[(i,j) for j in range(n) for i in range(j)];return [[tuple(p for k,p in enumerate(pairs[t:t+6]) if b&(32>>k)) for b in range(64)] for t in range(0,len(pairs),6)]
def go(k,n,expected):
 name=f'r3{k}_{n}.g6'+('.gz' if k==6 and 11<=n<=16 or k==7 and n==21 else '');cache=Path(tempfile.gettempdir())/'ramsey_graph6';cache.mkdir(exist_ok=True);paths=[DATA/name,DATA/'pauli-realization-catalogues'/name,cache/name];p=next((p for p in paths if p.exists()),None)
 if p is None:p=paths[-1];p.write_bytes(urllib.request.urlopen(BASE+name,timeout=60).read())
 h=Counter();L=lut(n)
 with (gzip.open(p,'rb') if name.endswith('.gz') else p.open('rb')) as f:
    for s in f:
        s=s.strip();assert s[0]==63+n and len(s)==1+len(L);edges=[e for T,b in zip(L,s[1:]) for e in T[b-63]];h[ig.Graph(n,edges).count_automorphisms()]+=1
 assert sum(h.values())==expected;print(k,n,expected,sum(c*(factorial(n)//a) for a,c in h.items()),flush=True)
if __name__=='__main__':
 if '7' not in sys.argv:
    for n,e in enumerate([1,2,3,7,14,37,100,356,1407,6657,30395,116792,275086,263520,64732,2576,7],1):go(6,n,e)
 if '6' not in sys.argv:go(7,21,1118436);go(7,22,191)
