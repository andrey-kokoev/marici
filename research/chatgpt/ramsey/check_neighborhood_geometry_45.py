"""Match the seven witness rows to sites; try all affine Paley label alignments."""
from itertools import combinations
from check_color_selected_moves import trial,H,key
from check_24_peak_embedding import edge,m

new=sorted(set(range(24))-set(m)); rows=[{i for i in range(17) if edge(m[i],v)} for v in new]

def fits(points,g,y):
    # Each site may choose its own cutoff, sign, and score.
    source=H(g,y); d=tuple(a-b for a,b in zip(y,source))
    def scores(x):
        a,b=(u-v for u,v in zip(x,y)); return (a*a+b*b,a*d[0]+b*d[1],a*d[1]-b*d[0])
    ranked=[sorted(((scores(x)[k],i) for i,x in enumerate(points))) for k in range(3)]
    masks=set()
    for seq in ranked:
        for items in (seq,seq[::-1]):
            for n in (5,6,7):
                if items[n-1][0]!=items[n][0]: masks.add(frozenset(i for _,i in items[:n]))
    return masks

def bestmatch(allowed):
    used={0}
    for choices in allowed:
        used|={s|1<<j for s in used for j in choices if not s>>j&1}
    return max(s.bit_count() for s in used)

for side in (True,False):
    pts,old,labs=trial(side); align=[]
    for k in range(1,17):
        if all(edge(m[k*labs[a]%17],m[k*labs[b]%17])==old[key(a,b)] for a,b in combinations(pts,2)):
            for b in range(17): align.append([(k*labs[x]+b)%17 for x in pts])
    for q in ((3,-4),(5,-4)):
        fresh=[H(q,x) for x in pts if H(q,x) not in pts]; opts=[fits(pts,q,y) for y in fresh]; best=0
        for perm in align:
            masks=[frozenset(i for i,v in enumerate(perm) if v in row) for row in rows]
            best=max(best,bestmatch([[j for j,s in enumerate(masks) if s in o] for o in opts]))
        print('side',side,'center',q,'alignments',len(align),'max matched',best,'of 7')
