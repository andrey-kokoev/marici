"""Frozen gate: for two marked ports on this five-port parent, test the three other ports and their free path sites. Evaluate all other parents after fixing the gate on 352/4 vs 224/1. No child supplied to gate."""
from ga_frame_trial import S,P,parents,graph,check,grow,combinations
from collections import Counter

def gate(c,g,m):
    U=set(range(5))-set(m)
    if any(c>>P.index(e)&1 for e in combinations(sorted(U),2)):return False,(),()
    free=sorted(set(range(9))-{g-1,g}-set().union(*(S[i] for i in U)))
    # Earliest available site is always a maximum independent-set choice on a path.
    pick=[]
    for x in free:
        if not pick or x>pick[-1]+1:pick.append(x)
    return len(pick)>=3,free,pick

def verdict(c,g,m):
    a=graph(10,[(*s,g) if i in m else s for i,s in enumerate(grow(S,g))],c)
    return not check(a,32767,3,7)
if __name__=='__main__':
    for c,g in ((352,4),(224,1)):print('control',c,g,gate(c,g,(3,4)),verdict(c,g,(3,4)))
    counts=Counter();w={};signature={};clashes=[]
    for c in sorted(set(parents)-{352,224}):
        for g in range(1,9):
            for m in P:
                reject,F,I=gate(c,g,m);bad=verdict(c,g,m);assert not reject or bad
                counts[reject,bad]+=1;w.setdefault((reject,bad),(c,g,m,F,I))
                if F:
                    k=(c,m,len(F));v=(g,F,I,reject,bad)
                    for old in signature.setdefault(k,[]):
                        if old[-2]!=reject and old[-1]!=bad:clashes.append((k,old,v))
                    signature[k].append(v)
    print('held out',counts,'examples',w);print('same parent, mark, free count',clashes[:1])
