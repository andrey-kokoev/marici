"""Check the closed top-half count against independent BLISS enumeration."""
from ramsey_cover_diagonal_eleven import extend, counts_after_deletion, independent_masks


def top_half(n):
    assert n >= 4
    return (n**3-n)//6 + n*n+n+2 - n*n//4 + (n==4)


def main():
    level = {():1}
    for n in range(11):
        if n>=4:
            pairs=set()
            for g in level:
                # Count independent sets directly; only large rows need deletion counts.
                ind=independent_masks(g); a=len(ind)
                if a<=2**(n-1):continue
                i=counts_after_deletion(g)
                pairs.add((a,0));pairs.update((a,i[p]) for p in ind)
            assert len(pairs)==top_half(n)
            print(f'k={n+1}: {len(pairs)} top-half pairs')
        if n<10:level=extend(level)


if __name__=='__main__':main()
