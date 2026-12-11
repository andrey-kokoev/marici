"""Partition each new diagonal support into isolate lifts and the residual.
Requires python-igraph. All sets include the formal zero second base.
"""
from ramsey_cover_diagonal_eleven import extend, counts_after_deletion, independent_masks


def main():
    old=set();level={():1}
    print('k  new  lifted  keep-only  delete-only  both  residual  odd-a  even-a')
    for n in range(11):
        isolated=set();core=set()
        for adj in level:
            dest=isolated if 0 in adj else core
            i=counts_after_deletion(adj);a=i[0]
            dest.add((a,0));dest.update((a,i[d]) for d in independent_masks(adj))
        keep={(2*a,2*b) for a,b in old}-old
        delete={(2*a,b) for a,b in old}-old
        new=(core|isolated)-old; lift=keep|delete;res=new-lift
        assert lift==isolated-old and res==core-old-isolated
        odd=sum(a%2 for a,b in res)
        print(n+1,len(new),len(lift),len(keep-delete),len(delete-keep),len(keep&delete),len(res),odd,len(res)-odd,flush=True)
        old|=new
        if n<10:level=extend(level)
    assert len(old)==24082


if __name__=='__main__':main()
