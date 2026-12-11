"""Sequential experiment: keep a first-write hinge free, then impose the
13-state's shared-pole equation. No order-17 coordinates are used. Scalar
operations support ordinary floats (discovery) and intervals (certificate).
"""
from itertools import combinations
from check_local_square_double_return_36 import forward


def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,s):return tuple(x*s for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sq(a,b):d=sub(a,b);return dot(d,d)


def seed_eight(t,sqrt,polarity):
    h=sqrt(5);r=sqrt((5+h)/10);X=r*(h-1)/4;Y=(1+h)/4;B=-r*(1+h)/4
    a=(r,0,0);head=(X,Y,0);n=(B,0.5,0);b=(B,-0.5,0);w=(X,-Y,0);Z=(0,0,1)
    mid=scale(add(a,b),0.5);v=sub(w,mid)
    x=add(mid,add(scale(v,(1-t*t)/(1+t*t)),scale(Z,sqrt(dot(v,v))*2*t/(1+t*t))))
    y=sub(w,Z);axis=sub(b,a) # perpendicular to xy by mirror symmetry
    p=add(scale(add(x,y),0.5),scale(axis,polarity*sqrt((1-sq(x,y)/4)/dot(axis,axis))))
    return [a,head,n,b,w,p,x,y]


def arms(P,rows,sqrt,mask):
    result=[]
    for i,row in enumerate(rows):
        a,b,c=[P[v] for v in row];u=sub(b,a);v=sub(c,a);n=cross(u,v);d=dot(n,n)
        offset=scale(add(scale(cross(v,n),dot(u,u)),scale(cross(n,u),dot(v,v))),1/(2*d))
        result.append(add(add(a,offset),scale(n,(1 if mask>>i&1 else -1)*sqrt((1-dot(offset,offset))/d))))
    return result


def gate(t,sqrt,rows,polarity,mask):
    P=seed_eight(t,sqrt,polarity);A=arms(P,rows,sqrt,mask)
    u,v,w=(sub(x,A[0]) for x in A[1:]);M=(cross(v,w),cross(w,u),cross(u,v));det=dot(u,M[0])
    disp=scale(add(add(scale(M[0],dot(u,u)),scale(M[1],dot(v,v))),scale(M[2],dot(w,w))),1/(2*det))
    return dot(disp,disp)-1,P+[add(A[0],disp)]+A


def graphs():
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)};m=0,1
    eight,t=forward(g,m,None);G,t=forward(eight,m,t)
    rows=[sorted(G[v]&eight.keys()) for v in sorted(G.keys()-eight.keys()) if G[v]&eight.keys()]
    return G,t,rows


def forced_bridge(P,G,H):
    # Each three-contact row has one already occupied trilateration solution.
    # Reflect that old point through the plane of its three contacts.
    bridge={}
    for x in H.keys()-G.keys():
        row=H[x]&G.keys()
        if len(row)!=3:continue
        i,j,k=sorted(row);old,=set.intersection(*(G[v] for v in row))
        normal=cross(sub(P[j],P[i]),sub(P[k],P[i]))
        bridge[x]=sub(P[old],scale(normal,2*dot(sub(P[old],P[i]),normal)/dot(normal,normal)))
    a,b=bridge;assert b in H[a]
    return sq(bridge[a],bridge[b])


def audit():
    from mpmath import iv
    iv.dps=45
    G,tag,rows=graphs()
    # Discovered by varying one hinge, using only the live eight's next write.
    # Fixed branch conventions here are a witness, not a universal selection rule.
    a,b='0.8153951719804','0.8153951719806'
    left=gate(iv.mpf(a),iv.sqrt,rows,1,0)[0];right=gate(iv.mpf(b),iv.sqrt,rows,1,0)[0]
    assert left*right<0
    val,P=gate(iv.mpf([a,b]),iv.sqrt,rows,1,0)
    # Interval division/square root was evaluated over the whole bracket.
    # Poles or undefined normals would invalidate these finite enclosures.
    assert -1<val and val<1
    for i,j in combinations(G,2):
        d=sq(P[i],P[j]);assert d>0
        if j in G[i]:assert 1 in d   # equality follows at the scalar root by construction
        else:assert d<1 or d>1
    # Each arm is the intersection of three unit spheres. The two normal
    # sides exhaust its possible locations, independently for the four rows.
    # A finite circumsphere computation on every branch rules out coplanar
    # degeneracy; every alternative misses the unit pole over the full box.
    t=iv.mpf([a,b])
    for mask in range(1,16):
        residual,_=gate(t,iv.sqrt,rows,1,mask)
        assert abs(residual)>iv.mpf('.064') and abs(residual)<1600
    print('All 15 other arm-side assignments fail the unit pole condition.')
    # Verify all non-incidences before reading the next move.
    H,_=forward(G,(0,1),tag);d=forced_bridge(P,G,H)
    assert iv.mpf('0.87897')<d and d<iv.mpf('0.87898')
    print('Regular seed to 13 by one scalar hinge equation. Root bracket:',a,b)
    print('Next move: forced reflected points have squared distance in (0.87897,0.87898), not 1.')

if __name__=='__main__':audit()
