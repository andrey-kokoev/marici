"""Compare the reflected carrier with the radial carrier, without graph labels.
Count the distinct radial encodings allowed by the marked seed cycle alone.
"""
from itertools import combinations,permutations
from check_cga_isolated_root import P,Q,shape,axes,flip


def turn(z):return -z[1],z[0]
def orbit(z):
    out=[]
    for _ in range(4):out.append(z);z=turn(z)
    return out

from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    live=set(shape)|{flip(z,s) for z in shape for s in axes}
    radial={(0,0)}.union(*(orbit(z) for z in shape[1:]))
    assert len(radial)==len(live)==17
    print('reflected extent',[(min(z[k] for z in live),max(z[k] for z in live)) for k in range(2)])
    print('overlap',len(radial&live),'absent rotated tip',turn(turn(turn(Q))) not in live)
    squares={x*x%17 for x in range(1,17)};found=0;relations=set();pairs=list(combinations(sorted(radial),2))
    for r,s,a in permutations(range(1,17),3):
        code={(0,0):0}
        for z,t in zip(shape[1:],(1,r,s,a)):
            code.update(zip(orbit(z),[t*pow(4,k,17)%17 for k in range(4)]))
        if len(set(code.values()))!=17:continue
        def red(u,v):return (code[u]-code[v])%17 in squares
        if all(red(u,v)==(j-i in (1,4)) for (i,u),(j,v) in combinations(enumerate(shape),2)):
            evidence.add('radial alignment',(0,0),code);found+=1;relations.add(tuple(red(*e) for e in pairs))
    print('bijective alignments retaining seed',found,'distinct pair relations',len(relations))

    return evidence

if __name__=='__main__':cli(audit)
