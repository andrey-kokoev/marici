"""Test every subset of exterior red rectangles. Glue along identically labeled edges. A closed surface requires two incident faces on each used edge and one circle in every used vertex link (including two-edge circles)."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
from ramsey_sheet_red_rectangles import run


def connected(nodes,edges):
    seen={next(iter(nodes))}
    while True:
        new=seen|{v for e in edges if seen.intersection(e) for v in e}
        if new==seen:return seen==nodes
        seen=new


def main():
    faces=run()['squares']; edges=[{tuple(sorted((q[i-1],q[i]))) for i in range(4)} for q in faces]; keys=sorted(set.union(*edges)); bits=[sum(1<<keys.index(e) for e in es) for es in edges];even=0; closed=[]; skipped=Counter()
    boundary=prev=0
    for j in range(1,1<<len(faces)):
        mask=j^(j>>1);boundary^=bits[(mask^prev).bit_length()-1];prev=mask
        if boundary:continue
        even+=1;ids=[i for i in range(len(faces)) if mask>>i&1];degree=Counter(e for i in ids for e in edges[i]);verts=set().union(*degree)
        if set(degree.values())!={2}:skipped['edge degree']+=1;continue
        if not connected(verts,degree):skipped['disconnected']+=1;continue
        links=defaultdict(list)
        for i in ids:
            q=faces[i]
            for k,v in enumerate(q):links[v].append((q[k-1],q[(k+1)%4]))
        if not all(connected(set().union(*es),es) for es in links.values()):skipped['vertex link']+=1;continue
        closed.append(dict(faces=[faces[i] for i in ids],rows=sorted({x for i in ids for x in faces[i][::2]}),anchors=sorted({x for i in ids for x in faces[i][1::2]}),VEF=[len(verts),len(degree),len(ids)],chi=len(verts)-len(degree)+len(ids),max_common_edges=max(len(edges[i]&edges[k]) for i,k in combinations(ids,2))))
    return dict(subsets=(1<<len(faces))-1,nonempty_even=even,rejections=skipped,connected_closed=closed)
if __name__=='__main__':
    result=main();print(result);(Path(__file__).resolve().parents[1]/'results/ramsey_closed_square_subsets.json').write_text(json.dumps(result,indent=2)+'\n')
