"""External diagnostic of rows which can support a five-vertex continuation."""
from collections import Counter
from itertools import combinations
from check_guard_row_pairs import masks,row_masks,trial


def compatibility(g):
    rows=row_masks(g);n=len(rows);M=(1<<n)-1
    def clashes(k,red):
        out=[0]*n
        for q in masks(g,k,red):
            js=[i for i,s in enumerate(rows) if (s&q==q if red else s&q==0)]
            col=sum(1<<i for i in js)
            for i in js:out[i]|=col
        return out
    red=clashes(2,True);blue=clashes(3,False)
    adj=[M&~(a&b) for a,b in zip(red,blue)]
    return rows,adj


def ids(m):
    while m:
        z=m&-m;m-=z;yield z.bit_length()-1


def census(adj):
    assert all(not m>>i&1 for i,m in enumerate(adj))
    # Every member of a group of five must survive. Delete an edge with fewer
    # than three shared neighbors, and a triangle with fewer than two possible partners.
    a=adj.copy(); sizes=[]
    while True:
        total=sum(m.bit_count() for m in a)//2;sizes.append(total)
        for i in range(len(a)):
            for j in list(ids(a[i]>>i<<i)):
                common=a[i]&a[j]
                if common.bit_count()>=3 and any((common&a[k]).bit_count()>=2 for k in ids(common)):continue
                a[i]^=1<<j;a[j]^=1<<i
        if total==sum(m.bit_count() for m in a)//2:break
    return sizes,sum(bool(m) for m in a)

def split_pairs(rs,a):
    classes={k:sum(1<<i for i,r in enumerate(rs) if r>>17==k) for k in (1,2,3)}
    counts=[0]*4
    for i in ids(classes[1]):
        for j in ids(a[i]&classes[2]):
            b=a[i]&a[j]&classes[3];counts[0]+=1;counts[1]+=bool(b)
            counts[2]+=any(a[k]&b for k in ids(b))
            counts[3]+=any(a[l]&a[k]&b for k in ids(b) for l in ids(a[k]&b))
    return counts

if __name__=='__main__':
    G,_=trial(17);V=set(range(19))
    for diff in ((1,4,6,8),(1,3,6,8)):
        g=[s&V for s in G[:19]]
        for i in diff:g[18]^={i};g[i]^={18}
        rs,a=compatibility(g);print(diff,len(rs),census(a),split_pairs(rs,a),flush=True)
