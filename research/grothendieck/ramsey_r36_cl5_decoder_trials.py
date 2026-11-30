"""Finite three-way readout audit. Same unpacked Cl(5,0) encoding as the affine
certificate. No factor is an input to a score or to the lookup. Exact products
on 7*8! named cores; additionally test 20,000 random orders per core. Uses
NumPy (uv run --with numpy python ...). Counts are not global probabilities."""
from itertools import permutations,combinations
from pathlib import Path
import numpy as np

V=list(range(17)); I,J=np.array(list(combinations(V,2))).T
E=[m for m in range(32) if m.bit_count()%2==0];O=[m^1 for m in E]; F=np.zeros((136,32),dtype=np.int32);G=F.copy()
for h,(i,j) in enumerate(zip(I,J)):
 i,j=int(i),int(j);d=j-i;F[h,E[i]]+=d;F[h,O[i]]+=d;F[h,E[16-j]]+=d;F[h,O[16-j]]-=d;G[h,E[d-1]]=1;G[h,O[d-1]]=2*(i+1)-(18-d)
sign=np.array([[(-1)**sum((j%(1<<h)).bit_count() for h in range(5) if i>>h&1) for j in range(32)] for i in range(32)],dtype=np.int32); masks=np.arange(32);other=masks[None,:]^masks[:,None];phase=sign[masks[None,:],other]

def product(adj,orders):
 chunks=[];tags=[]
 for rows in np.array_split(orders,(len(orders)+511)//512):
    X=adj[rows[:,I],rows[:,J]];a=X@F;b=X@G
    z=(a[:,None,:]*b[:,other]*phase).sum(axis=2,dtype=np.int32);chunks.append(z);tags.append(adj[rows[:,9],rows[:,12]].astype(bool))
 return np.concatenate(chunks),np.concatenate(tags)

def collision(z,y):
 key=np.ascontiguousarray(z).view(np.dtype((np.void,z.shape[1]*z.itemsize))).ravel();order=np.argsort(key);same=key[order[1:]]==key[order[:-1]];bad=same & (y[order[1:]]!=y[order[:-1]]);return int(len(y)-same.sum()),int(bad.sum())

def tests(z,y):
    # Each test permits either threshold orientation. Overlapping min-max
    # intervals refute a single threshold for both classes on this domain.
    count=works=0
    def add(f):
        nonlocal count,works
        a,b=f[y],f[~y];works+=int((a.max()<b.min()) or (b.max()<a.min()));count+=1
    t=z.astype(np.int64)
    for i in range(32):
        for j in range(i,32):add(t[:,i]*t[:,j])
    e=t*t
    for k in range(5):add(e[:,[m.bit_count()==k for m in masks.tolist()]].sum(axis=1))
    add(e.sum(axis=1));return count,works
if __name__=='__main__':
    subset=[0,1,6,8,9,11,12,14];orders=np.tile(V,(40320,1));orders[:,subset]=np.array(list(permutations(subset)));rng=np.random.default_rng(4362);results=[];tags=[]
    src=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
    for rec in src.read_text().splitlines():
        bits=''.join(f'{ord(c)-63:06b}' for c in rec[1:]);adj=np.zeros((17,17),dtype=np.int32)
        for i,j in zip(I,J):adj[i,j]=adj[j,i]=int(bits[j*(j-1)//2+i]);
        z,y=product(adj,orders);results.append(z);tags.append(y)
        if len(results)==1:
            assert y[0];print('quadratic thresholds (tested,working)',tests(z,y),flush=True)
        z,y=product(adj,rng.permuted(np.tile(V,(20000,1)),axis=1));results.append(z);tags.append(y)
    Z,Y=np.concatenate(results),np.concatenate(tags);print('records,positive,negative,distinct products,opposite-mark adjacencies',len(Y),int(Y.sum()),int((~Y).sum()),*collision(Z,Y),flush=True)
