"""Does the composed projectivity move the mark across itself? No target colors."""
from collections import Counter
from itertools import combinations
from check_harmonic_mark_range import det, harmonic, pencil_pairs, range_data


def action(u,v,mark,lines):
    x,y,a,b=range_data(u,v,mark,lines)
    def k(z):return harmonic(*a,harmonic(*b,z))
    col1,col2=k((1,0)),k((0,1))
    is_id=col1[1]==col2[0]==0 and col1[0]==col2[1]!=0
    if not det(x,y):return 'collapsed mark',is_id
    p,q=k(x),k(y)
    ds=[det(i,j) for i in (x,y) for j in (p,q)]
    if 0 in ds:return 'shared endpoint',is_id
    return ('separate' if ds[0]*ds[1]*ds[2]*ds[3]<0 else 'do not separate'),is_id


if __name__=='__main__':
    seed=((-1,0),(1,0),(1,1),(0,2),(-1,2)); lines=pencil_pairs(seed); mark=seed[:2]
    r={e:action(*e,mark,lines) for e in combinations(sorted(lines),2)}
    assert all(val==action(*e[::-1],mark,lines) for e,val in r.items())
    print(Counter(val for val,_ in r.values()))
    witness=((-3,0),(-1,2),(0,3),(1,4))
    assert all(y-x==3 for x,y in witness)
    assert all(r[e]==('shared endpoint',True) for e in combinations(witness,2))
    print('identity with distinct projected ends on all six pairs:',witness)
