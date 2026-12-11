"""Compare recorded and reflected starts up to exact graph isomorphism.
An isomorphism identifies states; it is NOT a construction move."""
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_source_growth import spoke_layer
from check_flag_square_entry import entry_row
from check_source_boundary_write import append_rows,source_step
p,_=two_arm_step(initial_pair());S=set(range(5));A=set(range(8));eight,C,U=shared_square(p,(0,1));runs=[]
for perm in [(0,1,2,3),(0,3,2,1)]:
    corners=tuple(C[i] for i in perm);src=spoke_layer(eight,corners,tuple(U[i] for i in perm));order=list(range(8))+[8+corners.index(v) for v in C]+[12];src=[{j for j,w in enumerate(order) if w in src[v]} for v in order];r,_=entry_row(src,S,A,(3,5));g=append_rows(src,[r]);runs.append(source_step(g,earlier=A))

def maps(g,h,marks):
    n=len(g);dom={v:{w for w in range(n) if len(g[v])==len(h[w]) and all((v in M)==(w in M) for M in marks)} for v in range(n)}
    def walk(d,m):
        if not d:yield m;return
        v=min(d,key=lambda i:len(d[i]))
        for w in sorted(d[v]):
            rest={u:{x for x in D if x!=w and ((u in g[v])==(x in h[w]))} for u,D in d.items() if u!=v}
            if all(rest.values()):yield from walk(rest,{**m,v:w})
    return list(walk(dom,{}))
for n in (13,14,16,17):
    V=set(range(n));g,h=([r&V for r in run[:n]] for run in runs);M=[S,A,{12}]+([{13}] if n>=14 else []);free=maps(g,h,[]);fr=maps(g,h,M);edge=maps(g,h,M+[{0},{1}]);print(n,'unmarked',len(free),'seed+eight+tip/pivot',len(fr),'seed-edge images',sorted({(f[0],f[1]) for f in fr}),'directed seed retained',len(edge));
    if n==17:print('maps of seed and last vertex',[(tuple(f[i] for i in range(5)),f[16]) for f in fr])
