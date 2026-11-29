"""A conditional forward test, not a catalogue fit. New literal triples end at 9. Interpret each as the complete red support of a distinct port on a fixed red path. Compare the same port pair with the new column hidden. The two truncated supports are NOT old three-red rows."""
from itertools import combinations
from collections import Counter


def triples(k):
    return {q for q in combinations(range(1,k+1),3) if min(q[1]-q[0],q[2]-q[1])>=2}


def legal(k,p,q,link):
    # Vertices 1..k are columns; the other two are ports. Check (3,k).
    u,v=k+1,k+2; E={(i,i+1) for i in range(1,k)}|{(i,u) for i in p}|{(i,v) for i in q}
    if link:E.add((u,v))
    V=range(1,v+1)
    return (not any(all(e in E for e in combinations(c,2)) for c in combinations(V,3)) and
            not any(all(e not in E for e in combinations(c,2)) for c in combinations(V,k)))


def main():
    fresh=sorted(triples(9)-triples(8));assert len(fresh)==15 and all(q[-1]==9 for q in fresh)
    checks=Counter()
    for p,q in combinations(fresh,2):
        for color in (False,True):
            before=legal(8,p[:-1],q[:-1],color);after=legal(9,p,q,color)
            checks['R' if color else 'B',before,after]+=1
    assert checks=={('B',True,True):105,('R',False,False):50,('R',True,False):55}
    print(dict(checks))
if __name__=='__main__':main()
