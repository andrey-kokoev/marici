"""Keep the original label frame. Count one-stay stars at depth three by center type."""
from collections import Counter
from ramsey_one_stay_positions import bins, positions
from ramsey_singleton_destination_gate import PARENTS, extend, independent


def families(g,s,arms):
    h=extend(g,s)
    for t in arms:h=extend(h,t)
    I=set(independent(h)); a=max(map(int.bit_count,I))
    M={t for t in I if t.bit_count()==a}
    F={t for t in I if any(not t&m for m in M)}
    return h,I,M,F


def main():
    for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
        small,large=[families(g,s,arms) for arms in ((2,k,2|k),(0,2|k,2|k))]
        _,I,M,F=small; _,J,N,H=large
        assert len(I)==256 and len(J)==260 and M==N and F==H
        unions=Counter(u|v for u in F for v in F if any(not (u|v)&m for m in M))
        def leaves(c):return sum(w for t,w in unions.items() if not t&c)
        for h,rows,_,_ in (small,large):
            bad=sum(leaves(c) for c in rows-F); good=sum(leaves(c) for c in F)
            got=(bad,bad+2*good,bad+good)
            assert got==positions(bins(h))[2]
            print(name,len(rows),'bad/good',bad,good,'positions',got)
        print(name,'lost/gained centers and their weights',[(len(cs),sum(map(leaves,cs))) for cs in (I-J,J-I)])

if __name__=='__main__':main()
