"""Compare two distinguished pairs of lines in point pencils. No SAT solver.
The perpendicular bisector gives a common projective range, including infinity.
"""
from itertools import combinations
from collections import Counter
from check_meet_project_step import foot, join


def pencil_pairs(seed):
    copies=[seed]
    for i in range(1,5):
        l=join(seed[i],seed[(i+1)%5]); copies.append(tuple(tuple(2*t-z for t,z in zip(foot(p,l),p)) for p in seed))
    out={}
    for c in copies:
        for i,p in enumerate(c):
            # Retained blades keep their original generating pair of supports.
            out.setdefault(p,(join(c[i-1],p),join(p,c[(i+1)%5])))
    return out


def relation(u,v,lines):
    dx,dy=v[0]-u[0],v[1]-u[1];sx,sy=u[0]+v[0],u[1]+v[1]
    def trace(l):
        # Meet with x=(u+v)/2 + t*(-dy,dx). Use homogeneous t to keep ideal meets.
        a,b,c=l; n=2*c-a*sx-b*sy;d=2*(-a*dy+b*dx);assert n or d;return n,d
    A,B=map(trace,lines[u]);C,D=map(trace,lines[v]); det=lambda a,b:a[0]*b[1]-a[1]*b[0]
    k=[det(a,b) for a in (A,B) for b in (C,D)];shared=k.count(0)
    if shared:return ('one shared trace' if shared==1 else 'two shared traces')
    return 'separate' if k[0]*k[1]*k[2]*k[3]<0 else 'do not separate'


if __name__=='__main__':
    seed=((-1,0),(1,0),(1,1),(0,2),(-1,2));lines=pencil_pairs(seed);sites=sorted(lines);assert len(sites)==17
    r={e:relation(*e,lines) for e in combinations(sites,2)};assert all(v==relation(*e[::-1],lines) for e,v in r.items())
    print('pairs:',Counter(r.values()))
    for f in combinations(sites,4):
        ks={r[e] for e in combinations(f,2)}
        if len(ks)==1:
            print('constant four:',[tuple(map(int,p)) for p in f],ks);break
    else:
        from itertools import product
        types=sorted(set(r.values()));possible=[]
        for b in product((0,1),repeat=len(types)):
            d=dict(zip(types,b));
            if all(len({d[r[e]] for e in combinations(f,2)})==2 for f in combinations(sites,4)):possible.append(d)
        print('valid binary readouts',possible)
