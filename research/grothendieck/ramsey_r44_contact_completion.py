"""Recover B links solely from the two contact designs, pair vetoes and the
saturated degree. Verify both completed assignments directly on 17 sites."""
from itertools import combinations
from collections import Counter
from ramsey_r44_contact_design import V,E,blocks,quotas,decompose

def complete(design):
    cols=[set(blocks[b]) for b in design];must=set();may=set()
    for i,j in combinations(V,2):
        hit=cols[i]&cols[j];miss=set(V)-cols[i]-cols[j];yes=not any(E(a,b) for a,b in combinations(hit,2));no=all(E(a,b) for a,b in combinations(miss,2));assert yes or no
        if yes:may.add((i,j))
        if not no:must.add((i,j))
    assert must<=may and all(sum(v in p for p in may)==4 for v in V)
    edges={p for p in combinations(V,2) if E(*p)}|{(a,16) for a in V}|{(a,8+j) for j in V for a in cols[j]}|{(8+i,8+j) for i,j in may}
    assert all(sum(i in p for p in edges)==8 for i in range(17));hist=Counter(sum(e in edges for e in combinations(t,2)) for t in combinations(range(17),4));assert hist[0]==hist[6]==0
    return len(must),28-len(may),len(may-must),sum(hist.values())
if __name__=='__main__':
    for design in sorted(decompose(quotas)):print('pair vetoes (true,false,undecided); four-sets checked:',complete(design))
