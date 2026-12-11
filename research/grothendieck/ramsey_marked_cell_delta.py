"""Cancel parent-side signed type multiplicities BEFORE reading local marked triangles.
The older signed-type factorization is used to explain (not generate) the independent
incoming-row-free prediction. Counts of input stay rows are not a speed claim.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from ramsey_stay_complete_cell import cell,independent,PARENTS
from ramsey_marked_full_transport import predict

@lru_cache(None)
def marked(key,fails=0):
    g,tests=key;I=independent(g);P=[sum(1<<j for j,t in enumerate(I) if not s&t) for s in I];N=[sum(1<<j for j,t in enumerate(I) if all(x&(s|t) for x in tests)) for s in I];degrees=[sum(1<<i for i,t in enumerate(I) if t.bit_count()==d) for d in range(1+max(map(int.bit_count,I)))];out=[Counter() for _ in range(3)]
    for pat in range(7):
        if fails>0 and pat&fails:continue
        full=(1<<len(I))-1;anyrow=[full]*len(I);bad=[full^v for v in N]
        A,B,C=[P if pat>>k&1 else N if fails==0 else bad if fails>0 and fails>>k&1 else anyrow for k in range(3)];inc=(pat>>1).bit_count()
        for i,mask in enumerate(A):
            while mask:
                z=mask&-mask;mask-=z;allowed=B[i]&C[z.bit_length()-1]
                for d,m in enumerate(degrees):out[pat.bit_count()][d+inc]+=(m&allowed).bit_count()
    return out


def analyze():
    (ba,sa),(bb,sb)=[cell(g,True) for g in PARENTS];co=Counter();before=Counter();active=Counter();size=defaultdict(Counter);terms=[]
    for j in range(3):
        A,B=(sa,sb) if j==0 else (ba,bb)
        for key in A.keys()|B.keys():
            if not A[key] and not B[key]:continue
            before[j]+=1;delta=B[key]-A[key]
            if not delta:continue
            active[j]+=1;local=marked(key)[j];c=Counter({d:v*delta for d,v in local.items()});size[j,len(key[0])].update(c);terms.append((abs(c[3]),j,key,A[key],B[key],c[3],sum(c.values())))
            for d,v in c.items():co[j,d]+=v
    m=max(terms,key=lambda t:t[0]);print('candidate/noncancelled',dict(before),dict(active),'largest single marked term by degree3',m)
    print('delta by (positive pairs, surviving labels)',[(k,(sum(v.values()),v[3])) for k,v in sorted(size.items())]);print('rows by pattern',[[co[j,d] for d in range(1,6)] for j in range(3)])
    parts=defaultdict(Counter)
    for key in ba.keys()|bb.keys():
        delta=bb[key]-ba[key]
        if not delta:continue
        for mask in [-1,*range(1,8)]:
            order=0 if mask==-1 else mask.bit_count();sgn=(-1)**order
            for j,row in enumerate(marked(key,mask)):
                for d,v in row.items():parts[j,order][d]+=sgn*v*delta
    for j in range(3):
        correction=(co[j,3]-sum(parts[j,k][3] for k in range(4)),sum(v for (jj,d),v in co.items() if jj==j)-sum(sum(parts[j,k].values()) for k in range(4)));print('positive pairs',j,'pair IE degree3/total',[(parts[j,k][3],sum(parts[j,k].values())) for k in range(4)],'remaining triple correction',correction)
    ca,cb=[predict(g)[0] for g in PARENTS];assert all(sum(co[j,d] for j in range(3))==cb[d]-ca[d] for d in set(ca)|set(cb));return size

if __name__=='__main__':analyze()
