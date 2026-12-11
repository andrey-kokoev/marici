"""Necessary conditions for a center, not a graph completion or fitted chart."""
from itertools import combinations,permutations
from check_cga_isolated_root import P,Q,shape,axes,flip,canonical
from check_isolated_ordered_pullback import admissible,words,read


from reflected_field_evidence import Evidence,cli

def test():
    evidence=Evidence()
    sq={x*x%17 for x in range(1,17)}
    seeds=[(16,1,*rest) for rest in permutations(range(1,17),3)
           if len({frozenset(x*pow(4,k,17)%17 for k in range(4)) for x in (1,*rest)})==4
           and all((((b-a)%17 in sq)==(j-i in (1,4))) for (i,a),(j,b) in combinations(enumerate((16,1,*rest)),2))];assert len(seeds)==4
    ws=[w for w in words() if admissible(w)]
    live=set(shape)|{flip(x,s) for s in axes for x in shape};valid={}
    for x in sorted(live-set(shape)):
        pins={}
        for i,z in enumerate(shape):
            r=read(x,z,ws)
            if sum((a-b)**2 for a,b in zip(x,z))==4:r.add(True)
            if z==P:r.add(canonical(x))
            assert len(r)<=1
            if r:pins[i]=r.pop()
        fits=[c for c in seeds if all((c[i] in sq)==b for i,b in pins.items())];
        if fits:
            copy,=([flip(z,s) for z in shape] for s in axes if x in [flip(z,s) for z in shape]); holes=[i for i,z in enumerate(copy) if z not in shape and z!=x]
            def admits(c):
                evidence.add('seed and candidate',x,dict(zip(shape,c))|{x:0});found=False
                for vals in permutations(set(range(1,17))-set(c),len(holes)):
                    row=dict(zip(holes,vals));row.update({i:c[shape.index(z)] for i,z in enumerate(copy) if z in shape});row[copy.index(x)]=0
                    if all(((row[i]-row[j])%17 in sq)==(j-i in (1,4)) for i,j in combinations(range(5),2)):
                        found=True;evidence.add('home',x,dict(zip(shape,c))|{z:row[i] for i,z in enumerate(copy)})
                return found
            valid[x]=(len(fits),sum(admits(c) for c in fits))
    print('seed possibilities',seeds);print('center candidates (number of compatible seed alignments)',[(tuple(map(int,x)),k) for x,k in valid.items()])

    return evidence

if __name__=='__main__':cli(test)
