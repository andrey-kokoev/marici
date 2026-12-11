"""Harmonic partners on the perpendicular bisector; exact projective range coordinates."""
from collections import Counter
from itertools import combinations
from check_pencil_separation import pencil_pairs


def det(a,b):return a[0]*b[1]-a[1]*b[0]


def harmonic(a,b,x):
    assert det(a,b)!=0
    return tuple(det(x,b)*i-det(a,x)*j for i,j in zip(a,b))


def range_data(p,q,mark,lines):
    dx,dy=q[0]-p[0],q[1]-p[1]; sx,sy=p[0]+q[0],p[1]+q[1]
    def trace(l):
        a,b,c=l;return 2*c-a*sx-b*sy,2*(b*dx-a*dy)
    def proj(z):return -(2*z[0]-sx)*dy+(2*z[1]-sy)*dx,2*(dx*dx+dy*dy)
    x,y=map(proj,mark)
    return x,y,tuple(map(trace,lines[p])),tuple(map(trace,lines[q]))


def relation(p,q,mark,lines):
    x,y,a,b=range_data(p,q,mark,lines)
    c,d=harmonic(*a,x),harmonic(*b,x)
    if not det(x,y) or not det(c,d):return 'coincident'
    z=det(x,c)*det(x,d)*det(y,c)*det(y,d)
    if not z:return 'coincident'
    return 'separate' if z<0 else 'do not separate'


if __name__=='__main__':
    seed=((-1,0),(1,0),(1,1),(0,2),(-1,2));lines=pencil_pairs(seed);v=sorted(lines)
    r={e:relation(*e,seed[:2],lines) for e in combinations(v,2)}
    assert all(b==relation(*e[::-1],seed[:2],lines) for e,b in r.items())
    hist=lambda f:Counter(r[e] for e in combinations(f,2))
    print('previous four:',hist(((-3,0),(-2,2),(-1,4),(2,3))))
    print('total:',Counter(r.values()))
    for f in combinations(v,4):
        if len(hist(f))==1 and 'coincident' not in hist(f):
            print('nondegenerate constant four:',f,hist(f));break
