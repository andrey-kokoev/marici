"""Uniform fixed-seed box certificate. Every faithful 5-cycle within eps of
these seed coordinates admits the full writer chain. Not a forward selector.
Uses exact rational inequalities and the contraction theorem."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from probe_spatial_witness_fit import carrier
from check_local_square_double_return_36 import forward
from check_spatial_witness_certificate import inverse

D=10**12
P=[[850650808352,0,0],[262865556060,809016994375,0],[-688190960236,500000000000,0],[-688190960236,-500000000000,0],[262865556060,-809016994375,0],[124078760945,-886943830299,-53126558531],[6095440334,-18759836369,-535139513484],[-122783419266,-926716196580,915107515886],[1033639815,-906927039848,-40698364075],[70566834645,-51269806436,472152329331],[-123145130359,0,-443268826767],[-19283642034,-59348947624,489583245677],[10578796360,-43995292063,464531968201],[-989545861,-3045509006,-524117765345],[438786405983,-387402989480,287588116969],[823205498343,421682132315,732113962245],[854655542773,-204138836089,-47218450921]]
COL=[31,25,23,20,41,16,28,44,33,48,39,37,34,47,18,29,38,46,17,36,32,35,42,49,22,50,27,19,26,45,40,43,15,21,30]


def sqrt_bounds(q):
    s=10**17; a=isqrt(q.numerator*s*s//q.denominator); return Q(a,s),Q(a+1,s)


def regular_box():
    # Radius sqrt((5+sqrt(5))/10). Each interval has positive endpoints
    # except the explicitly negated x-coordinate of vertices 2 and 3.
    l,h=sqrt_bounds(Q(5)); rl=sqrt_bounds((5+l)/10)[0];rh=sqrt_bounds((5+h)/10)[1]
    X=(rl*(l-1)/4,rh*(h-1)/4);Y=((1+l)/4,(1+h)/4);B=(-rh*(1+h)/4,-rl*(1+l)/4)
    neg=lambda z:(-z[1],-z[0]);half=(Q(1,2),Q(1,2));z=(0,0)
    return [((rl,rh),z,z),(X,Y,z),(B,half,z),(B,neg(half),z),(X,neg(Y),z)]


def blocked_first_write():
    # At the SAME regular pentagon, give the signed eight a different placement.
    # x=a+b-w, y=w+(0,-3/5,4/5). Keep the pole free on the x,y witness circle.
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)}; m=(0,1)
    eight,t=forward(g,m,None); thirteen,_=forward(eight,m,t)
    assert eight[5]=={6,7} and any({2,7}<=thirteen[v] for v in thirteen.keys()-eight.keys())
    q={i:[Q(x,D) for x in P[i]] for i in g}
    q[6]=[a+b-w for a,b,w in zip(q[0],q[3],q[4])];q[7]=[v+j for v,j in zip(q[4],(0,-Q(3,5),Q(4,5)))]
    # By regular_box each seed coordinate differs by <eps, so all coordinates
    # here differ by <3eps from q. All prescribed units hold by construction.
    for i,j in combinations(q,2):
        if j in eight[i]:continue
        d=[x-y for x,y in zip(q[i],q[j])];sq=sum(x*x for x in d);e=Q(6,10**10)
        err=2*e*sum(map(abs,d))+3*e**2
        assert sq-err>0 and abs(sq-1)>err
        if (i,j)==(6,7):assert sq+err<4  # circle for the pole is nondegenerate
        if (i,j)==(2,7):assert sq-err>4  # required next common witness impossible
    print('Same regular seed: a legal first write can also block the 8 -> 13 lift (required pair farther than 2).')


def audit():
    g=carrier();p=[[Q(v,D) for v in row] for row in P];eps=Q(1,10**10);r=Q(1,10**6)
    for q,box in zip(p,regular_box()):
        assert all(max(abs(a-x),abs(b-x))<eps for x,(a,b) in zip(q,box))
    J=[];rhs=[];nonedges=[];seps=[]
    for i,j in combinations(g,2):
        d=[a-b for a,b in zip(p[i],p[j])]; sq=sum(x*x for x in d); mag=sum(map(abs,d))
        if j in g[i]:
            if j<5:continue  # exact seed side lengths are a premise, not fitted
            # Only seed parameters may drift at the centre of the free box.
            rhs.append(abs(sq-1)+(2*eps*mag+3*eps**2 if i<5 else 0))
            J.append([2*d[c%3]*(int(c//3==i)-int(c//3==j)) for c in COL])
        else:
            drift=4*r*mag+12*r*r;nonedges.append(abs(sq-1)-drift);seps.append(sq-drift)
    assert len(J)==len(set(COL))==35 and min(COL)>=15
    A=inverse(J);norm=max(sum(map(abs,row)) for row in A)
    # In the entire box every derivative entry differs from the centre by
    # <=4r. At most six entries per row vary, even when the seed also drifts.
    L=norm*24*r; shift=max(sum(abs(x)*y for x,y in zip(row,rhs)) for row in A)
    assert L<1 and shift+L*r<r and min(nonedges)>0 and min(seps)>0
    print('Regular unit pentagon and every faithful seed within the specified rational box lift through order 17.')
    print('Rounded: contraction',float(L),'centre shift bound',float(shift),'squared nonedge gap',float(min(nonedges)))

if __name__=='__main__':
    audit();blocked_first_write()
