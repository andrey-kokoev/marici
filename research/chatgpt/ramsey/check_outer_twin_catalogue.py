"""External audit of the number of later vertices that miss both outer twins.
This calculation is not part of a write rule. Counts are of labelled embeddings.
"""
from check_parent_twin_scan import batches,count,njit,np,sys
from check_seed_copy_batch import build


@njit
def collect(H,G,D,assigned,used,image,hist,rows,copyhist,edgehist,localhist):
    if assigned==(1<<len(G))-1:
        pair=H[image[9]]|H[image[10]];outside=((1<<24)-1)^used
        singles=outside&~pair;k=count(singles);hist[k]+=1
        hmask=0
        for i in (5,7,9,10,11,12):hmask|=1<<image[i]
        left=H[image[5]]&hmask;right=H[image[11]]&hmask;copies=0
        for t in range(24):
            if outside>>t&1 and ((H[t]&hmask)==left or (H[t]&hmask)==right):copies+=1
            if singles>>t&1:
                r=0
                for i in range(len(G)):r|=((H[t]>>image[i])&1)<<i
                rows[r]+=1
        if len(G)>17:
            entrants=outside&~(H[image[1]]|H[image[11]])
            split=entrants&(H[image[7]]^H[image[17]])
            localhist[count(entrants),count(split)]+=1
        copyhist[copies]+=1
        edgehist[count(outside&H[image[7]]&H[image[12]])]+=1
        return
    l=-1;k=25
    for j in range(len(G)):
        if assigned>>j&1:continue
        c=count(D[j]&~used)
        if c==0:return
        if c<k:k=c;l=j
    vs=D[l]&~used
    for i in range(24):
        if not vs>>i&1:continue
        image[l]=i;d=D.copy()
        for j in range(len(G)):d[j]&=H[i] if G[l]>>j&1 else ~H[i]
        collect(H,G,d,assigned|1<<l,used|1<<i,image,hist,rows,copyhist,edgehist,localhist)


@njit
def scan_outer(ms,G,hist,rows,copyhist,edgehist,localhist):
    for r in range(len(ms)):
        H=ms[r]
        for t in range(24):
            if count(H[t])!=10:continue
            ns=H[t];ok=True
            for v in range(24):
                if ns>>v&1 and count(H[v]&ns)!=4:ok=False;break
            if not ok:continue
            for h in range(24):
                if not H[t]>>h&1 or count(H[h])<11:continue
                w=H[h]&ns
                for u in range(24):
                    if u==h or not ns>>u&1 or H[u]&ns!=w:continue
                    D=np.full(len(G),(1<<24)-1);image=np.full(len(G),-1);used=0;ass=0
                    for l,i in ((14,h),(13,t),(2,u)):
                        image[l]=i;ass|=1<<l;used|=1<<i
                        for j in range(len(G)):D[j]&=H[i] if G[l]>>j&1 else ~H[i]
                    collect(H,G,D,ass,used,image,hist,rows,copyhist,edgehist,localhist)


def audit(path,cone=False):
    if cone:
        from check_cone_transversal import build as cone_build
        g=cone_build()[0]
    else:g=build()[0]
    G=np.array([sum(1<<i for i in row) for row in g]);hist=np.zeros(8,dtype=np.int64);rows=np.zeros(1<<len(g),dtype=np.int64);w=1<<np.arange(24)
    copyhist=np.zeros_like(hist);edgehist=np.zeros_like(hist)
    localhist=np.zeros((8,8),dtype=np.int64)
    for _,H in batches(path):scan_outer(H@w,G,hist,rows,copyhist,edgehist,localhist)
    if cone:
        print('1,11 entrants and splitters:',[(a,b,int(localhist[a,b])) for a,b in zip(*np.nonzero(localhist))]);return
    print('by number of new outer pentagon copies:',copyhist.tolist(),'by number of new common contacts at 7,12:',edgehist.tolist())
    print('embeddings by number missing both twins',hist.tolist(),'distinct such rows',np.count_nonzero(rows))
    for r in np.flatnonzero(rows):print([i for i in range(len(g)) if r>>i&1],int(rows[r]))

if __name__=='__main__':audit(sys.argv[1],'cone' in sys.argv[2:])
