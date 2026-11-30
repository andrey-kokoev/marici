"""Export one actual construction record per affine orbit in the seven-label two-cover cell."""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
from ramsey_seven_two_cover_cell import classified

pairs=list(combinations(range(7),2)); fields=(1,2,4)
perms=[[tuple(sorted(((a*i+b)%7,(a*j+b)%7))) for i,j in pairs] for a in fields for b in range(7)]
images=[[1<<pairs.index(e) for e in p] for p in perms]
def orbit(mask):
    ix=[i for i in range(21) if mask>>i&1]
    return {sum(p[i] for i in ix) for p in images}

def run():
    family={m:k for m,k,_ in classified()}; remaining=set(family); rows=[]
    while remaining:
        O=orbit(next(iter(remaining)));assert len(O)==21 and O<=remaining
        m=min(O);k=family[m];assert all(family[x]==k for x in O);remaining-=O
        word=' '.join(''.join(str((m>>pairs.index(tuple(sorted((i,(i+d)%7)))))&1) for d in fields) for i in range(7))
        rows.append((m,k,word))
    counts=Counter(k for _,k,_ in rows);assert counts=={'small side':751,'double star':50,'two stars':110}
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['canonical_edge_mask','shape_family','bits_by_site_offsets_1_2_4']);wr.writerows(sorted(rows))
    print(len(rows),'records;',len(family),'fillings;',dict(counts))
if __name__=='__main__':run()
