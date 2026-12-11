"""External positive-witness probe ONLY. Not exhaustive: assumes an extra vertex
with the full triangle-free 13-core as its red neighborhood in the host.
"""
from check_parent_catalogue import prefix,batches,extend,np,sys
from itertools import combinations


def probe(path):
    g=[r&set(range(14)) for r in prefix(13)[:14]];core=set(range(13));g.append(core.copy())
    for i in core:g[i].add(14)
    for start,H in batches(path):
        rows,roots=np.where(H.sum(axis=2)==13)
        for j,p in zip(rows,roots):
            h=H[j];ns=np.where(h[p])[0];out=extend(g,h,14,int(p),sorted(core),ns)
            if out:
                assert all(bool(h[v,w])==(k in g[i]) for i,v in enumerate(out) for k,w in enumerate(out) if i<k)
                print('order-14 (plus diagnostic hub): line',start+j+1,'image',out,flush=True);return True
    print('no hub witness; absence would not exclude the prefix',flush=True);return False

if __name__=='__main__':probe(sys.argv[1])
