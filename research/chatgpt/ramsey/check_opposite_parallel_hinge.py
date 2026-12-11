"""Witness-driven candidate, not a derivation of the modular center."""
from check_cga_isolated_root import shape,flip,line


def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return sum(x*y for x,y in zip(a,b))

def pick(seed):
    p,q=seed[:2];d=sub(q,p)
    (a,b),=[(a,b) for a,b in zip(seed[1:],seed[2:]+seed[:1]) if det(d,sub(b,a))==0]
    v=sub(b,a);h=line(-v[1],v[0],a)
    z,=[z for z in (p,q) if 0<=dot(sub(z,a),v)<=dot(v,v)]
    return flip(z,h)

if __name__=='__main__':
    for k in (-1,1):
        def place(z):x,y=z;return 7+3*x-k*2*y,-1+2*x+k*3*y
        seed=tuple(map(place,shape));rev=(seed[1],seed[0],*seed[:1:-1]);assert pick(seed)==pick(rev)==place((-1,4))
    print('same point with mark reversed and under both test similarities')
