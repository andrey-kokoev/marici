"""Compare the two feasible endpoints, including degrees lost to cancellation.
With --through-ten, read the signed rows from the existing Rust diagonal check.
"""
import argparse
from collections import Counter,defaultdict
from ramsey_cover_diagonal_check import check_to_ten, diagonal
from ramsey_cover_support_prediction import counts_after_deletion
from ramsey_cover_union_mobius import shapes,independent_masks
from ramsey_root_cover_power_basis import load_bases


def visit(i,ind,f,maxf,levels):
    # Free graph only. A realization with p retained root neighbors gives
    # every degree from p to p+n-f by padding with excluded vertices.
    for d in ind:
        p=d.bit_count();a=i[0];levels[f][a,i[d]]|=1<<p;levels[f][a,0]|=1<<p
    if f==maxf:return
    for d in ind:
        visit([v+i[s|d] for s,v in enumerate(i)]+i,
              ind+[s|(1<<f) for s in ind if not s&d],f+1,maxf,levels)


def small_second_bases():
    # No order above six is needed at b<=14 (Mantel's bound).
    orders=defaultdict(set)
    for c in range(7):
        for g in shapes(c):
            b=len(independent_masks(g))
            if b<=14:orders[b].add(c)
            if (b,c) in ((8,3),(12,4)):assert g.count(0)>=2
    assert {b:cs for b,cs in orders.items() if len(cs)>1}=={8:{3,4},12:{4,5}}


def main():
    small_second_bases()
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--through-ten',action='store_true')
    maxk=10 if parser.parse_args().through_ten else 8
    ref=load_bases();tables={k:{(a,b,e):c for (j,a,b,e),c in v.inside.items() if j==0} for k,v in ref.items()}
    tables[8]=diagonal(8)[0]
    if maxk==10:tables.update(check_to_ten(tables[8]))
    levels=[defaultdict(int) for _ in range(maxk)]
    for f in range(8):
        for g in shapes(f):visit(counts_after_deletion(g),list(independent_masks(g)),f,maxk-1 if f==7 else f,levels)
    orders=defaultdict(lambda:defaultdict(set))
    for f,layer in enumerate(levels):
        for key,mask in layer.items():
            for p in range(f+1):
                if mask>>p&1:orders[key][p].add(f-p)
        k=f+1;sums=tables[k];summary=Counter();mixed=[]
        for (a,b),ps in sorted(orders.items()):
            low=min(ps);high=f-min(min(cs) for cs in ps.values())
            if sums.get((a,b,high),0):continue
            summary['top zero']+=1
            if len({c%2 for c in ps[low]})!=2:continue
            summary['mixed bottom']+=1;bottom=sums.get((a,b,low),0)
            if not bottom:summary['both zero']+=1
            if b>0 and b-a.bit_count()==2:summary['two carry mixed']+=1
            mixed.append((a,b,low,high,sorted(ps[low]),bottom))
        print('k',k,dict(summary),'first mixed:',mixed[:1], 'both zero:',[z[:4] for z in mixed if not z[-1]])
        if k==8:assert mixed==[(48,8,3,4,[3,4],-55440)]


if __name__=='__main__':main()
