"""A product-only four-way test that separates orientation from a changed pair.
The templates are the products of the empty, jm-only, eh-only and both-pair
incidence diagrams. Apply the SAME product and no fitted labels or thresholds.
Choose all closest templates, abstain on disagreement. Squared coefficient
distance is invariant under grade involution; jm and eh are mirror addresses.
To avoid the tiny scales of two-edge prototypes relative to a 17-core, include
a symmetric deterministic background equal to the mean density 1/3 off the
two queried pairs. This is a fixed test convention, not a Ramsey theorem.
"""
from pathlib import Path
import numpy as np
from ramsey_r36_cl5_decoder_trials import I,J,V,F,G,phase,other,product
M=(I==9)&(J==12);H=(I==4)&(J==7);sign=np.array([(-1)**i.bit_count() for i in range(32)])
labels=np.array([(0,0),(0,1),(1,0),(1,1)])
def times(a,b):return ((a* b[other])*phase).sum(axis=1)
# Numerators for edge weights in thirds; products scaled by nine.
T=[]
for jm,eh in labels:
 x=np.ones(len(I),dtype=np.int64);x[M]=3*jm;x[H]=3*eh;T.append(times(x@F,x@G))
T=np.array(T);assert np.array_equal(T*sign,T[[0,2,1,3]])
def decode(p):
 # All products exact; mask multiplication never exposes factors to this readout.
 d=((9*p[:,None,:].astype(np.int64)-T)**2).sum(axis=2);win=d==d.min(axis=1)[:,None];return np.array([[labels[w,j][0] if len(set(labels[w,j]))==1 else -1 for j in range(2)] for w in win])
if __name__=='__main__':
 src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6';total=np.zeros((2,3),int);rng=np.random.default_rng(4362)
 for k,rec in enumerate(src.read_text().splitlines()):
    bits=''.join(f'{ord(c)-63:06b}' for c in rec[1:]);adj=np.zeros((17,17),np.int32)
    for i,j in zip(I,J):adj[i,j]=adj[j,i]=int(bits[j*(j-1)//2+i]);
    orders=np.vstack([V,rng.permuted(np.tile(V,(1000,1)),axis=1)]);p,y=product(adj,orders);h=adj[orders[:,4],orders[:,7]];yr=np.column_stack([y,h]);d=decode(p);rev,_=product(adj,orders[:,::-1]);assert np.array_equal(p*sign,rev) and np.array_equal(decode(rev),d[:,::-1]);
    if not k:
        print('displayed jm,eh truth',yr[0],'readout',d[0]);swap=np.arange(17);swap[10],swap[12]=swap[12],swap[10];z,jmark=product(adj,swap[None,:]);assert not jmark[0] and adj[swap[4],swap[7]] and tuple(decode(z)[0])==(1,1);print('k,m swap: true (0,1), readout (1,1)');
    for a in (0,1):
        for b in (-1,0,1): total[a,b+1]+=np.count_nonzero((yr==a)&(d==b))
 print('rows truth 0,1; columns abstain,0,1',total.tolist())
