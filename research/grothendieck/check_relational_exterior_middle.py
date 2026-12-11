"""Bind the four-endpoint exterior carrier to the ACTUAL native G stage.

Uses endpoint arrows and native coefficient records. Does not use vertex
coordinates, precomputed rotations, or an external alignment frame.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, isqrt
from pathlib import Path
import json
import hashlib
from check_proton_relational_determination import reconstruct, mul, ZERO


def tr(A):
    return list(map(list, zip(*A)))


def mm(A, B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def ident(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def rank(A):
    A=[list(row) for row in A]
    if not A: return 0
    r=0
    for j in range(len(A[0])):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]
        v=A[r][j]; A[r]=[x/v for x in A[r]]
        for i in range(len(A)):
            if i!=r:
                v=A[i][j]; A[i]=[x-v*y for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r


def det(A):
    n=len(A)
    out=F(0)
    for p in permutations(range(n)):
        value=F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i in range(n): value*=A[i][p[i]]
        out+=value
    return out


def exterior(A,r):
    rows=list(combinations(range(len(A)),r))
    cols=list(combinations(range(len(A[0])),r))
    return [[det([[A[i][j] for j in c] for i in b]) for c in cols] for b in rows]


def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))


def main():
    root=Path(__file__).resolve().parents[2]
    source_path=root/'research/nima/inputs/proton-six-arrows.json'
    source_raw=source_path.read_bytes()
    arrows=json.loads(source_raw)['arrows']  # Coordinate values are NOT read.
    labels=sorted({x for edge in arrows for x in edge}); assert len(labels)==4
    generators=[]
    for chain in (arrows[:3],arrows[3:]):
        assert all(chain[i][1]==chain[(i+1)%3][0] for i in range(3))
        p=list(range(4))
        for a,b in chain: p[labels.index(a)]=labels.index(b)
        generators.append(tuple(p))
    group={tuple(range(4))}; todo=list(group)
    while todo:
        q=todo.pop()
        for p in generators:
            t=compose(p,q)
            if t not in group: group.add(t);todo.append(t)
    assert len(group)==12
    path=root/'research/nima/results/twelve-triangle-1836-arrows.json'
    raw=path.read_bytes()
    archive={(tuple(a['source']),tuple(a['target'])):
             (F(a['weight_real']),F(a['weight_imag_sqrt3'])) for a in json.loads(raw)}
    anchor=''.join(arrows[0]); a0=labels.index(arrows[0][0]); b0=labels.index(arrows[0][1])
    names={p:labels[p[a0]]+labels[p[b0]] for p in group}
    assert len(set(names.values()))==12
    rho={}
    for p,name in names.items():
        M=[]
        for i in range(3):
            row=[]
            for j in range(3):
                z=archive.get((('local',anchor,'xyz'[j]),('aligned',name,'xyz'[i])),ZERO)
                assert z[1]==0
                row.append(12*z[0])
            M.append(row)
        rho[p]=M
    assert all(mm(rho[p],rho[q])==rho[compose(p,q)] for p in group for q in group)
    selected={key:value for key,value in archive.items()
              if (key[0][0]=='local' and key[0][1]==anchor and key[1][0]=='aligned' and key[1][1]!=anchor)
              or (key[0]==('raw',anchor,'x') and key[1][:2]==('local',anchor))}
    assert reconstruct(sorted(names.values()),anchor,selected)==archive

    # Average one INTERNAL marked port/endpoint attachment over the source action.
    T=[[F(0) for j in range(4)] for i in range(3)]
    for p in group:
        for i in range(3): T[i][p[a0]]+=rho[p][i][0]/12
    TT=mm(T,tr(T)); scale2=TT[0][0]
    assert scale2>0 and TT==[[scale2*F(i==j) for j in range(3)] for i in range(3)]
    sn,sd=isqrt(scale2.numerator),isqrt(scale2.denominator)
    assert sn*sn==scale2.numerator and sd*sd==scale2.denominator
    s=F(sn,sd); J=[[x/s for x in row] for row in T]
    W=[[F(i==j)-F(1,4) for j in range(4)] for i in range(4)]
    assert mm(J,tr(J))==ident(3) and mm(tr(J),J)==W
    for p in group:
        Pi=[[F(i==p[j]) for j in range(4)] for i in range(4)]
        assert mm(J,Pi)==mm(rho[p],J)
    assert all(sum(row)==0 for row in J)
    native_ranks=[rank(exterior(J,r)) for r in range(5)]
    assert native_ranks==[1,3,3,1,0]

    pairs=list(combinations(range(4),2))
    boundary2=[[F(v==j)-F(v==i) for i,j in pairs] for v in range(4)]
    B=exterior(tr(J),2)
    assert rank(B)==3 and rank(boundary2)==3
    assert mm(boundary2,B)==[[F(0)]*3 for _ in range(4)]
    # Show the Pluecker polynomial vanishes IDENTICALLY on this 3D image.
    def polynomial_product(u,v):
        out={}
        for i in range(3):
            for j in range(3):
                key=tuple(sorted((i,j)));out[key]=out.get(key,F(0))+u[i]*v[j]
        return out
    polynomials=[polynomial_product(B[0],B[5]),polynomial_product(B[1],B[4]),polynomial_product(B[2],B[3])]
    keys=set().union(*polynomials)
    assert all(polynomials[0].get(k,0)-polynomials[1].get(k,0)+polynomials[2].get(k,0)==0 for k in keys)
    hostile=[F(1),F(0),F(0),F(0),F(0),F(1)]
    assert hostile[0]*hostile[5]-hostile[1]*hostile[4]+hostile[2]*hostile[3]==1
    assert any(x[0]!=0 for x in mm(boundary2,[[x] for x in hostile]))

    # Retain, rather than discard, the intrinsic uniform endpoint component.
    extended=[[F(1,2)]*4]+J
    assert mm(tr(extended),extended)==ident(4)
    extended_ranks=[rank(exterior(extended,r)) for r in range(5)]
    assert extended_ranks==[1,4,6,4,1]
    P=[[archive[(('raw',anchor,'xyz'[j]),('local',anchor,'xyz'[i]))] for j in range(3)] for i in range(3)]
    for i,j in combinations(range(3),2):
        for a,b in combinations(range(3),2):
            assert mul(P[i][a],P[j][b])==mul(P[i][b],P[j][a])
    print(json.dumps({'source_endpoint_count':4,'source_action_order':12,
                      'coordinate_values_used':False,'external_rotations_used':False,
                      'native_1836_manifest_match':True,
                      'intertwiner_J':[[str(x) for x in row] for row in J],
                      'domain_grade_dimensions':[comb(4,r) for r in range(5)],
                      'native_alignment_exterior_ranks':native_ranks,
                      'native_return_exterior_ranks':[1,1,0,0,0],
                      'bivector_coordinate_slots':6,'native_bivector_image_rank':3,
                      'pluecker_vanishes_identically_on_native_image':True,
                      'extended_retained_common_component_ranks':extended_ranks,
                      'extension_is_new_retained_data':True,
                      'source_sha256':hashlib.sha256(source_raw).hexdigest(),
                      'manifest_sha256':hashlib.sha256(raw).hexdigest(),
                      'all_checks_passed':True},indent=2))


if __name__=='__main__': main()
