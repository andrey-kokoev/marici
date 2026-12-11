"""Standalone verification: only Python stdlib and the row receipt.
Treat each line as a write, never alter an old mark. Check the applicable
clique bound on each prefix by inspecting cliques at their last vertex."""
from itertools import combinations
from pathlib import Path
import json

def verify(path):
    data=json.loads(path.read_text());rows=data['first_contacts_per_row'];a,b,c,entry,d,n=data['orders'];assert (a,b,c,entry,n)==(5,8,13,14,42) and entry<=d<=24 and len(rows)==n
    count=0
    for j,row in enumerate(rows):
        assert row==sorted(set(row)) and all(0<=i<j for i in row)
        k,l=(3,3) if j<a else (3,4) if j<b else (3,5) if j<c else (4,5) if j<d else (5,5)
        p=set(row);m=set(range(j))-p
        for side,size,color in ((p,k,True),(m,l,False)):
            for q in combinations(sorted(side),size-1):
                assert any((i in rows[h])!=color for i,h in combinations(q,2)),(j,q,color)
        count+=1
    for q in combinations(range(n),5):
        assert len({i in rows[h] for i,h in combinations(q,2)})==2,q
    print('Verified',count,'append-only rows; stages',data['orders'],'; every five-set has both signs.')
if __name__=='__main__':verify(Path(__file__).with_name('seed_ring42_path.json'))
