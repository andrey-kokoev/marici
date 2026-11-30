"""Labeled (3,7) prefix counts. Enumerate one representative per graph through
--core and count the last TWO ordered new labels without generating child
representatives. Their neighbor sets must be disjoint if the new pair is +;
if it is -, their union must meet every old all-minus five-set."""
import sys
from math import factorial
import igraph as ig
K=7

def family(g):
 ind=[0]
 for i in range(g.vcount()):
    b=sum(1<<j for j in g.neighbors(i));ind += [s|1<<i for s in ind if not s&b]
 big=[s for s in ind if s.bit_count()==6];ms=[s for s in ind if all(s&t for t in big)];return ms,ind

def two(ms,ind,n):
 allm=(1<<len(ms))-1;bit=[sum(1<<j for j,m in enumerate(ms) if m>>i&1) for i in range(n)]
 def hits(t):
    b=0
    while t:
        i=t&-t;b|=bit[i.bit_length()-1];t-=i
    return b
 five=[(t,hits(t)) for t in ind if t.bit_count()==5];ans=0
 for m in ms:
    ok=allm
    for t,h in five:
        if not t&m:ok&=h
    ans+=ok.bit_count()+(allm^hits(m)).bit_count()
 return ans

def run(core):
 level={()};expected=1
 for n in range(core+1):
    nxt=set();total=one=twos=0
    for es in level:
        g=ig.Graph(n,es);w=factorial(n)//g.count_automorphisms();total+=w;ms,ind=family(g);one+=w*len(ms)
        if n==core:twos+=w*two(ms,ind,n);continue
        for m in ms:
            h=g.copy();h.add_vertices(1);h.add_edges([(i,n) for i in range(n) if m>>i&1]);nxt.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
    assert total==expected;print(n,len(level),total,flush=True);expected=one;level=nxt
 print('last two',core+1,one,core+2,twos,flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
