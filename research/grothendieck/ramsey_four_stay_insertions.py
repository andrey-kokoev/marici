"""Ferrers-prefix readouts and the all-degree triangular block of bipartite shuffles."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import product
from math import prod
from ramsey_three_stay_zero_face import weight as bin_weight
from ramsey_three_stay_replacement_readout import cell,prove_sum,const,unit,add,shift,sc,mul


def union(choices):
    return [((-1)**(s.bit_count()+1),tuple(v for i,v in enumerate(choices) if s>>i&1)) for s in range(1,1<<len(choices))]

@lru_cache(None)
def split_ops():
    types=(1,2,6);edges=(3,5);out=defaultdict(Counter)
    for ct in product(range(4),repeat=3):
        events=[]
        for s in range(3):
            mask=sum(1<<i for i,v in enumerate(ct) if v<=s);caps={}
            for paid in range(8):
                if paid&~mask or paid.bit_count()>s:continue
                leave=mask^paid
                if any(leave&e==e for e in edges):continue
                elig=sum(1<<j for j,m in enumerate(types) if m&leave);caps[elig]=max(caps.get(elig,-1),s-paid.bit_count())
            if 0 in caps:events.append([(1,())]);continue
            events.append(union([(s,mask,k) for mask,k in caps.items()]))
        for choice in product(*events):
            es=sum((v for _,v in choice),());sign=prod(v for v,_ in choice);l=tuple(max((s+1 for s,m,k in es if m>>i&1),default=0) for i in range(3))
            for e in product(range(3),repeat=3):
                if any(sum(v for j,v in enumerate(e) if m>>j&1 and l[j]==s+1)>k for s,m,k in es):continue
                for bins in product(*(product(range(h),repeat=v) for h,v in zip(l,e))):
                    if any(sum(b<=s for j,seq in enumerate(bins) if m>>j&1 for b in seq)>k for s,m,k in es):continue
                    for q,w in bin_weight(tuple(sorted(ct+sum(bins,())))).items():out[l,*e][q]+=sign*w
    return {k:{e:v for e,v in z.items() if v} for k,z in out.items() if any(z.values())}


def main():
    n=0
    for i in product(range(6),repeat=3):
        if sum(i)>=4:cell(i,split_ops);n+=1
        if sum(i)==4 and i[2] and sum(i[1:])>=2:cell(i)  # supplement the d>=5 nested certificate
    # 2d times the (2,0) shuffle (d-2,0) value; clear denominator before prove_sum.
    d={unit[0]:1};u=shift(d,-2);c=const(2);z={};v=sc(d,2)
    prove_sum([((c,u,z),sc(v,2)),((u,c,z),sc(v,2)),((c,z,u),v),((u,z,c),v)],d,sc(mul(shift(d,3),add(mul(d,d),sc(d,-1),const(-4))),-1))
    print('split-cover cells:',n,'; degree-four nested base and closing shuffle pivot verified')

if __name__=='__main__':main()
