"""External induced-prefix audit, NEVER a constructor or choice of links.
Source: McKay's complete r45_24.g6 catalogue (pass its path as an argument).
Use the required 11 old neighbors of 14 as a lossless candidate filter.
"""
import hashlib,sys
from itertools import combinations
from pathlib import Path
import numpy as np
from check_other_route_capacity import prefix

HASH='83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0'


def batches(path):
    raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==HASH
    lines=np.frombuffer(raw,dtype='u1').reshape(-1,48);assert len(lines)==352366 and (lines[:,0]==87).all() and (lines[:,-1]==10).all()
    i,j=np.tril_indices(24,-1)
    for start in range(0,len(lines),512):
        x=lines[start:start+512,1:-1];bits=(((x[:,:,None]-63)>>np.arange(5,-1,-1,dtype='u1'))&1).reshape(-1,276)
        h=np.zeros((len(x),24,24),dtype='u1');h[:,i,j]=bits;h[:,j,i]=bits
        yield start,h


def extend(G,H,pivot,root,inside,subset):
    # Check both colors; keep only the side assignments fixed by the root.
    image={pivot:root};used={root};I=set(inside);S=set(map(int,subset));W=set(range(len(H)))
    cand={i:S if i in I else W-{root}-set(map(int,H[root].nonzero()[0])) for i in range(len(G)) if i!=pivot}
    def visit():
        if len(image)==len(G):return tuple(image[k] for k in range(len(G)))
        options=[(len(opts),i,opts) for i,C in cand.items() if i not in image for opts in [[v for v in C-used if all(bool(H[v,w])==(j in G[i]) for j,w in image.items())]]]
        _,i,opts=min(options)
        for v in opts:
            image[i]=v;used.add(v);ans=visit()
            if ans:return ans
            del image[i];used.remove(v)
        return None
    return visit()


def audit(path):
    G=prefix(13);pivot=14;inside=sorted(G[pivot]);k=len(inside);assert k==11
    target=sorted(len(G[v]&G[pivot]) for v in inside);kept=0
    for start,H in batches(path):
        deg=H.sum(axis=2);assert deg.max()<=13
        for d in range(k,14):
            rows,roots=np.where(deg==d)
            if not len(rows):continue
            ns=np.where(H[rows,roots])[1].reshape(-1,d)
            for seq in combinations(range(d),k):
                vs=ns[:,seq];local=H[rows[:,None,None],vs[:,:,None],vs[:,None,:]]
                keep=np.where((np.sort(local.sum(axis=2),axis=1)==target).all(axis=1))[0];kept+=len(keep)
                for t in keep:
                    h=H[rows[t]];ans=extend(G,h,pivot,int(roots[t]),inside,vs[t]);
                    if ans:
                        assert all(bool(h[v,w])==(j in G[i]) for i,v in enumerate(ans) for j,w in enumerate(ans) if i<j)
                        print('catalogue line (one-based)',1+start+rows[t],'prefix image',ans,flush=True);return True
    print('no induced parent; degree-matched subsets',kept,flush=True);return False

if __name__=='__main__':audit(sys.argv[1])
