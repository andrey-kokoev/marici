"""Exact existence of a faithful unit-distance placement of the local writer's
17-state in Euclidean R^3. Rational box + contraction; no solver needed.
The affine triples specify normalized finite point blades in spatial PGA.
"""
from fractions import Fraction as Q
from itertools import combinations
from check_local_square_double_return_36 import forward
from probe_spatial_witness_fit import carrier

P=[[-63108308809,315742905725,-296920641787],[774775656705,271346391441,247119255512],[60167853590,-428153716384,253059531607],[821695614320,211283467968,358868590318],[39599237405,-411452602449,381782424983],[23855436737,-478934551723,342062664959],[647552214782,-374583689759,-432607088332],[-875639312844,-96952687987,129932866833],[488775038510,765475643604,93635734798],[-121117635106,244214491697,690559296222],[159335402699,35224388226,-504864582976],[-244780681361,422861466471,680586781712],[-145332211444,233771829039,-467790172276],[-873030996494,-92790060698,123942822202],[-179164558785,-790603588942,-53836947234],[-73684376063,179129658053,-274044487354],[-431237196810,-723362772890,-514176518674]]
COL=[21,3,27,43,39,35,32,18,49,7,17,9,37,0,31,2,36,6,34,15,29,46,38,20,13,12,19,40,24,47,5,16,41,42,10,50,45,8,4,30]


def inverse(A):
    n=len(A); M=[r+[Q(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[j],M[i]=M[i],M[j]
        v=M[j][j];M[j]=[x/v for x in M[j]]
        for i in range(n):
            if i!=j and (v:=M[i][j]):M[i]=[x-v*y for x,y in zip(M[i],M[j])]
    return [r[n:] for r in M]


def audit():
    g=carrier();p=[[Q(x,10**12) for x in row] for row in P];r=Q(1,10**9)
    E=[];J=[];F=[];gaps=[];seps=[]
    for i,j in combinations(g,2):
        d=[u-v for u,v in zip(p[i],p[j])]; sq=sum(x*x for x in d)
        if j in g[i]:
            E.append((i,j));F.append(sq-1)
            J.append([2*d[c%3]*(int(c//3==i)-int(c//3==j)) for c in COL])
        else:
            # Each coordinate difference changes by <=2r throughout the box.
            err=4*r*sum(map(abs,d))+12*r*r
            gaps.append(abs(sq-1)-err);seps.append(sq-err)
    assert len(E)==len(set(COL))==40
    A=inverse(J); norm=max(sum(map(abs,row)) for row in A)
    # Freeze the 11 unselected coordinates. With T(x)=x-A F(x), DT at
    # the centre vanishes. Six Jacobian entries per row vary by <=4r each.
    L=24*r*norm; shift=max(abs(sum(x*y for x,y in zip(row,F))) for row in A)
    assert L<1 and shift+L*r<r
    assert min(gaps)>Q(58,100000) and min(seps)>Q(59,1000000)
    # Check whether the original equal-height/equilateral prototype could
    # work rigidly: a pole pair is also a pair of witnesses in another cell.
    cells={(i,j):g[i]&g[j] for i,j in combinations(g,2) if len(g[i]&g[j])==3}
    assert len(cells)==8 and {(0,2),(1,11)}<=cells.keys() and {0,2}<=cells[1,11]
    # The same certificate transports along the marked seed's symmetries.
    seed={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            f={i:((a+i*(h-a))%5 if i<5 else i) for i in g};G=seed;t=None
            for _ in range(3):G,t=forward(G,(a,h),t)
            assert {f[i]:{f[j] for j in row} for i,row in g.items()}==G
    print('Exact rational inequalities passed. 40 unit edges, 96 nonedges, 8 triple-witness cells; all ten marks.')
    print('Rounded diagnostics: contraction',float(L),'centre shift',float(shift),'nonedge squared-distance gap',float(min(gaps)))

if __name__=='__main__':audit()
