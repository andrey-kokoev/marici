"""Track the two references through actual adjacent transpositions. Flatness is tested separately from the stronger rule 'only these two occupants move'."""
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).resolve().parents[1]/'results';rows=list(r for r in combinations(range(1,8),3) if min(y-x for x,y in zip(r,r[1:]))>=2)
def labels(r):
    b=sorted(set(range(1,8))-set(r));return [f'R{r.index(i)+1}' if i in r else f'B{b.index(i)+1}' for i in range(1,8)]
def mirror(r):return tuple(8-i for i in r[::-1])
def flip(t):return t[0]+str((5 if t[0]=='B' else 4)-int(t[1:]))
def frame(r,control):
    t=labels(r)
    if control and r in [(2,5,7),(1,3,6)]:
        a,b=('B1','B2') if r==(2,5,7) else ('B4','B3');i,j=t.index(a),t.index(b);t[i],t[j]=t[j],t[i]
    return t

def run():
    prev=json.loads((D/'ramsey_marked_147_directed_request.json').read_text());routes=[[(1,4,7),(2,4,7),(2,5,7)],[(1,4,7),(1,5,7),(2,5,7)]];edges={};ms={};cross=set()
    for r in rows:
        for mode in (False,True):assert frame(mirror(r),mode)==list(map(flip,reversed(frame(r,mode))))
        for q in rows:
            if sum(abs(x-y) for x,y in zip(r,q))!=1:continue
            i,=set(r)-set(q);j,=set(q)-set(r);assert abs(i-j)==1;t=labels(r);cross.add((t[j-1],t[i-1]));t[i-1],t[j-1]=t[j-1],t[i-1];assert t==labels(q);edges[r,q]=(i,j)
    def step(r,q,v,mode):return frame(q,mode).index(frame(r,mode)[v-1])+1
    for mode in (False,True):
        sq=0;nonlocal_moves=0
        for (r,q),(i,j) in edges.items():
            for v in range(1,8):assert step(q,r,step(r,q,v,mode),mode)==v
            nonlocal_moves+=any(step(r,q,v,mode)!=v for v in range(1,8) if v not in (i,j));
        for r,q in combinations(rows,2):
            mid=[w for w in rows if (r,w) in edges and (w,q) in edges];
            for x,y in combinations(mid,2):
                sq+=1;assert all(step(x,q,step(r,x,v,mode),mode)==step(y,q,step(r,y,v,mode),mode) for v in range(1,8))
        paths=[]
        for route in routes:
            state=(2,4,1);record=[state];
            for r,q in zip(route,route[1:]):state=tuple(step(r,q,v,mode) for v in state);record.append(state)
            paths.append(record)
        assert paths[0][-1]==paths[1][-1];ms['nonlocal_control' if mode else 'literal']=dict(paths=paths,nonlocal_directed_slides=nonlocal_moves,diagonal_checks=sq)
    for r in set(routes[0]+routes[1]):
        t=prev['square_type_control'][''.join(map(str,r))];assert (labels(r)[t['typed_B']-1],labels(r)[t['typed_RorN']-1])==('B1','R2')
    assert ms['literal']['paths'][0][-1]==(1,5,2) and ms['nonlocal_control']['paths'][0][-1]!=(1,5,2);out=dict(order=['original B@2','proposed transverse R@4','original R@1'],direct_crossings=sorted(cross),results=ms);(D/'ramsey_marked_rank_transport.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':run()
