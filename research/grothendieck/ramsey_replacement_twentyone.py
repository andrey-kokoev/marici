"""The saturated five-vertex cover test, not the full order-21 conjecture."""
from sys import argv


def signatures():
    neighborhoods=[s for s in range(32) if s.bit_count()>=3]
    avoid=[sum(1<<j for j,s in enumerate(neighborhoods) if not s&t) for t in range(32)]
    a=sum(1<<v.bit_count() for v in avoid);hist={};total=0
    for c in range(32):
        compatible=[v for t,v in enumerate(avoid) if not t&c];p=avoid[c]
        while True:
            b=sum(1<<(v&~p).bit_count() for v in compatible);hist[b]=hist.get(b,0)+1;total+=1
            if not p:break
            p=(p-1)&avoid[c]
    assert total==a==65732 and len(hist)==352
    return a,hist


if __name__=='__main__':
    a,bs=signatures()
    for b in sorted(bs):print(a,b)
