"""Exact external scan. The old red edges (13,2) and (13,14) have the
same FOUR common red neighbors; neither can have any further common neighbor.
Filter on this necessary condition, then test every remaining old link.
"""
from numba import njit
from check_parent_catalogue import batches,prefix,np,sys
from itertools import combinations


@njit
def count(x):
    n=0
    while x:x&=x-1;n+=1
    return n


@njit
def search(H,G,D,assigned,used,image):
    if assigned==(1<<len(G))-1:return True
    l=-1;k=25
    for j in range(len(G)):
        if assigned>>j&1:continue
        c=count(D[j]&~used)
        if c==0:return False
        if c<k:k=c;l=j
    vs=D[l]&~used
    for i in range(24):
        if not vs>>i&1:continue
        image[l]=i;d=D.copy()
        for j in range(len(G)):d[j]&=H[i] if G[l]>>j&1 else ~H[i]
        if search(H,G,d,assigned|1<<l,used|1<<i,image):return True
    return False


@njit
def scan(ms,G,third=False,more13=-1,require_deficit=False):
    seeds=0
    for r in range(len(ms)):
        H=ms[r];full=(1<<24)-1
        for h in range(24):
            if count(H[h])<11:continue
            for t in range(24):
                if not H[h]>>t&1 or (more13>=0 and count(H[t])!=8+more13):continue
                w=H[h]&H[t]
                if count(w)!=4:continue
                if require_deficit:
                    deficit=False
                    for v in range(24):
                        if H[t]>>v&1 and count(H[t]&H[v])<4:deficit=True;break
                    if not deficit:continue
                for u in range(24):
                    if u==h or not H[t]>>u&1 or H[h]>>u&1 or H[t]&H[u]!=w:continue
                    if third and not any_third(H,h,t,u,w):continue
                    seeds+=1;D=np.full(len(G),full);image=np.full(len(G),-1);used=0;ass=0
                    for l,i in ((14,h),(13,t),(2,u)):
                        image[l]=i;ass|=1<<l;used|=1<<i
                        for j in range(len(G)):D[j]&=H[i] if G[l]>>j&1 else ~H[i]
                    if search(H,G,D,ass,used,image):return r,image,seeds
    return -1,np.empty(0,dtype=np.int64),seeds


@njit
def any_third(H,h,t,u,w):
    for v in range(24):
        if v!=h and v!=u and H[t]>>v&1 and H[t]&H[v]==w:return True
    return False


def audit(path,third=False,more13=-1,require_deficit=False):
    g=prefix(13);assert g[13]&g[14]==g[13]&g[2]=={3,4,6,8} and {2,14}<=g[13] and 14 not in g[2]
    # Local disjointness certificate: future neighbors of 13 miss 2 and 14.
    # If two such neighbors miss one another, each old blue triple below
    # must be hit. The edge (0,1) then assigns opposite halves of W.
    W=g[13]&g[14];assert all(j not in g[i] for i,j in combinations(W,2))
    assert {0,1}<=g[13] and 1 in g[0]
    for v in (0,1):assert all(j not in g[i] for i,j in combinations((v,2,14),2))
    assert g[0]&W=={3,6} and g[1]&W=={4,8}
    G=np.array([sum(1<<i for i in row) for row in g]);w=1<<np.arange(24);seeds=0
    for start,H in batches(path):
        r,image,n=scan(H@w,G,third,more13,require_deficit);seeds+=n
        if r>=0:
            assert len(set(image))==len(g) and all(bool(H[r,image[i],image[j]])==(j in g[i]) for i,j in combinations(range(len(g)),2))
            assert all(not any(all(bool(H[r,i,j])==color for i,j in combinations(q,2)) for q in combinations(range(24),k)) for k,color in ((4,True),(5,False)))
            print('order-15 witness, line',start+r+1,'image',image.tolist(),flush=True);return True
    print('no embedding; checked',start+len(H),'hosts and',seeds,'root triples',flush=True);return False

if __name__=='__main__':audit(sys.argv[1],'third' in sys.argv[2:],next((int(s) for s in sys.argv[2:] if s.isdigit()),-1),'deficit' in sys.argv[2:])
