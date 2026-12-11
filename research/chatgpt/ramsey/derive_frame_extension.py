"""One-orbit extension policy. Build the predecessor from its forced support
frame. Neither circulant offsets, a permutation table, nor a C4 matrix are inputs.
"""
from itertools import combinations
from derive_square_seed import unit_fill
from check_longest_segment_growth import independence


def main():
    # Four arms: in a [3,5] predecessor every red neighborhood has at most 4.
    m=5-1;n=1+3*m;g=[set() for _ in range(n)]
    def link(i,j):g[i].add(j);g[j].add(i)
    def v(t,i):return 1+t*m+i%m
    for i in range(m):
        a,s,p=(v(t,i) for t in range(3))
        for x,y in [(0,a),(a,s),(a,p),(v(0,i+1),p),(s,v(1,i+1)),(p,v(2,i+2)),(s,v(2,i+1))]:link(x,y)
    # These are frame coordinates, not row numbers in a displayed matrix.
    # Coordinate 0 is the root. The three roles and cyclic indices define rot.
    def rot(x):return 0 if not x else v((x-1)//m,x%m)
    assert all({rot(j) for j in g[i]}==g[rot(i)] for i in range(n))
    core=[sum(1<<j for j in r) for r in g];assert independence(core)((1<<n)-1)==4
    # Add one full orbit. Take pair orbits in decreasing size, subject to no triangle.
    unseen=set(combinations(range(m),2));orbs=[]
    while unseen:
        i,j=min(unseen);orb={tuple(sorted(((i+t)%m,(j+t)%m))) for t in range(m)};unseen-=orb;orbs.append(orb)
    new=set()
    for orb in sorted(orbs,key=lambda o:(-len(o),tuple(sorted(o)))):
        cand=new|orb
        if not any(set(combinations(q,2))<=cand for q in combinations(range(m),3)):new=cand
    print('new red links',sorted(new));assert new=={(0,1),(1,2),(2,3),(0,3)}
    # Recover attachment coverage/sign choices directly in these frame coordinates.
    fours=[q for q in combinations(range(n),4) if all(j not in g[i] for i,j in combinations(q,2))];lit={}
    for t in range(3):
        for i in range(m):lit[v(t,i)]=(t+1)*(-1 if i%2 else 1)
    clauses=[{lit[x] for x in q if x} for q in fours];clauses=[c for c in clauses if not any(-x in c for x in c)]
    facts,_=unit_fill(clauses,[1]);assert len(facts)==3
    rep=[v(t,0 if t+1 in facts else 1) for t in range(3)]
    def pick(i,sg):return rep[i] if sg==1 else rot(rot(rep[i]))
    ban=[]
    for i,j in combinations(range(3),2):
        for a in (-1,1):
            for b in (-1,1):
                if pick(j,b) in g[pick(i,a)]:ban.append({-a*(i+1),-b*(j+1)})
    facts,_=unit_fill(ban,[1]);assert len(facts)==3
    seed=[pick(t,1 if t+1 in facts else -1) for t in range(3)];print('seed',seed)
    g.extend(set() for _ in range(m));
    for i,j in new:link(n+i,n+j)
    for j in range(m):
        for x in seed:link(n+j,x)
        seed=[rot(x) for x in seed]
    rows=[sum(1<<j for j in r) for r in g];tri=sum(len(g[i]&g[j]) for i,j in combinations(range(len(g)),2) if j in g[i])//3
    blue=independence(rows)((1<<len(g))-1);print('order, red edges, red triangles, largest blue clique:',len(g),sum(map(len,g))//2,tri,blue);assert (tri,blue)==(0,5)
    return rows

if __name__=='__main__':main()
