"""Read the same reflected anchor in all five negative-star classes, including its collision."""
from check_no_left_frame_triangles import reflect
from check_no_left_top_line_cells import geom,k,point,mirror_frame
from check_no_left_top_metric_tests import setup,BASE,EXTRA,name,FILE,json,combinations,pivot

def run():
    p,g=geom(k);sites=list(map(point,list(p)+[g(i,x) for i in range(3) for x in p]));(A,B),(C,E),(U,V)=[(sites[a],sites[b]) for a,b in mirror_frame(p,g)]
    right=lambda x:reflect(x,A,C);P,S,N=map(right,(U,B,E));slant=lambda x:reflect(x,C,S);top=lambda x:reflect(x,S,N);W,T=top(A),top(C)
    assert (P,N,E,W,T,slant(A),slant(N))==tuple(sites[i] for i in (0,4,9,16,17,11,14))
    assert sum((a-b)**2 for a,b in zip(W,V))==4*(2*k-1)**2/(1+k*k)
    rs,fs=setup();rule=json.loads(FILE.read_text());tested=[]
    for i,((ns,t),f) in enumerate(zip(rs,fs,strict=True)):
        pat=''.join('+' if t[1,j]==1 else '-' for j in (10,11,14))
        if pat=='+++':continue
        w=16 if 16 in ns else 10
        if w==10:
            from fractions import Fraction
            pp,gg=geom(Fraction(1,2));assert gg(1,pp[0])==gg(2,pp[1]) and i==2
        v=t.copy();tag=''.join(str(int(e in f)) for e in BASE+(EXTRA,))
        for e,b in t.items():
            if e[1]==16 and not b:v[e]=1 if name(e) in rule[tag] else 2
        assert not v[1,17];v[1,17]=2
        def force(q,e,b):
            assert set(q)<=set(ns) and e!=pivot
            assert all(v[h]==3-b for h in combinations(sorted(q),2) if h not in (pivot,e));assert v[e] in (0,b);v[e]=b
        force((1,4,9,17),(9,17),1)
        for h in (11,14):
            if v[tuple(sorted((h,w)))]==1:force((9,w,h,17),(h,17),2)
        triangles=[q for q in ((1,4,11),(1,4,14),(0,11,14)) if all(v[e]==2 for e in combinations((*q,17),2))];assert triangles;tested.append((i,pat,w,triangles))
    assert len(tested)==5;print(tested)

if __name__=='__main__':run()
