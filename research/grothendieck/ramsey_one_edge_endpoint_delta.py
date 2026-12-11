"""One new positive edge at depth three. Count isolate choices by endpoint overlap."""
from collections import Counter
from ramsey_star_center_delta import families, PARENTS
from ramsey_one_stay_positions import bins, positions


def endpoint_terms(rows,M,F):
    isolates=sorted(F)
    allowed={x:sum(1<<i for i,z in enumerate(isolates) if any(not (x|z)&m for m in M)) for x in F}
    terms=Counter()
    # The two slots of the edge are labeled; support pairs are ordered.
    for x in rows:
        X=allowed.get(x,0)
        for y in rows:
            if x&y:continue
            Y=allowed.get(y,0)
            terms['both']+=(X&Y).bit_count()
            terms['one-good-pair' if X and Y else 'bad-endpoint']+=(X^Y).bit_count()
    return terms


def main():
    for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
        top_totals=[]
        for arms in ((2,k,2|k),(0,2|k,2|k)):
            h,I,M,F=families(g,s,arms); t=endpoint_terms(I,M,F)
            b,u,v=(t[k] for k in ('bad-endpoint','one-good-pair','both'))
            pred=b,b+2*u+v,b+u+2*v
            assert pred==positions(bins(h))[1]
            print(name,len(I),'bad endpoint / all good with one or two good pairs',b,u,v,'stay positions',pred)
            top_totals.append(tuple(map(sum,zip(*positions(bins(h,require_good_pair=True)).values()))))
        delta=tuple(y-x for x,y in zip(*top_totals))
        assert len(set(delta))==1
        print(name,'all shapes, old maximum witness only: shift by position',delta)

if __name__=='__main__':main()
