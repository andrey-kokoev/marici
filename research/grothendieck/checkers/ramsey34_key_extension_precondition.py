"""Exact backward precondition of each header insertion. No stored witness or endpoint."""
from itertools import combinations
from collections import deque
from ramsey34_directed_readout_growth import T,key


def run():
    H=[1,-1];queue=deque();oldkeys=set();models={frozenset()}
    while True:
        keys={key(*e) for e in combinations(H,2)}; new=sorted(keys-oldkeys)
        trials={m|frozenset(chosen) for m in models for n in range(len(new)+1) for chosen in combinations(new,n)}
        def pass_new(m,size):
            for sub in combinations(H[:-1],size-1):
                colors=[key(*e) in m for e in combinations((*sub,H[-1]),2)]
                if (all(colors) if size==3 else not any(colors)):return False
            return True
        t={m for m in trials if pass_new(m,3)};f={m for m in trials if pass_new(m,4)};joint=t&f
        print('headers',len(H),'old models',len(models),'trials',len(trials),'triangle',len(t),'four',len(f),'joint',len(joint),'old models extendible',len({m&oldkeys for m in joint}))
        if len(new)==1 and joint:print('new key',new[0], 'valid colors', sorted({new[0] in m for m in joint}))
        if not joint:
            for sub in combinations(H[:-1],2):
                q=(*sub,H[-1]);ks=[key(*e) for e in combinations(q,2)]
                if all(all(k in m for k in ks) for m in trials):print('forced red triangle',q,ks)
            break
        oldkeys,models=keys,joint
        for x in H:
            for y in H[1:2]+H[:1]+H[2:]:
                z=T(x,y)
                if z not in H and z not in queue:queue.append(z)
        if not queue:break
        H.append(queue.popleft())
if __name__=='__main__':run()
