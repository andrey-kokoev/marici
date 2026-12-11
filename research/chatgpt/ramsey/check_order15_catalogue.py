"""External audit ONLY. The optional path is the downloaded McKay graph6 file.
Default: verify the order-14 counterexample without the catalogue or Node.
Full: python -B check_order15_catalogue.py PATH/TO/r45_24.g6
"""
import json, subprocess, sys
from itertools import combinations
from pathlib import Path
from check_entry_star_audit import base
from check_boundary_orientation import legal


SHA='83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0'
EXAMPLE=r'W?CXhPYcXePo_FJ[g\}ihXDbKGTRgQMD]wJF\IrETwW]WAN'
IMAGE=(12,13,18,16,7,17,0,1,6,10,8,5,23,9)


def graph6(s):
    assert len(s)==47 and ord(s[0])-63==24
    bits=''.join(f'{ord(c)-63:06b}' for c in s[1:]);rows=[set() for _ in range(24)]
    for (i,j),b in zip(((i,j) for j in range(24) for i in range(j)),bits,strict=True):
        if b=='1':rows[i].add(j);rows[j].add(i)
    return rows


def counterexample(h):
    host=graph6(EXAMPLE);m={e:e[1] in host[e[0]] for e in combinations(range(24),2)};legal(m,24)
    assert len(set(IMAGE))==14
    assert all((j in h[i])==(IMAGE[j] in host[IMAGE[i]]) for i,j in combinations(range(14),2))
    assert all({i for i,a in enumerate(IMAGE) if a in host[v]}!=h[14] for v in set(range(24))-set(IMAGE))


def check(path=None):
    h,_=base();counterexample(h);print('Verified order-14 extension missing the primary row.')
    if path is None:return
    matcher=Path(__file__).with_name('audit_order15_embeddings.cjs')
    cmd=['node',str(matcher),str(path),json.dumps([sum(1<<i for i in r) for r in h])]
    for before in (False,True):
        result=json.loads(subprocess.check_output(cmd+(['--before-primary'] if before else [])))
        assert result['sha256']==SHA and result['lines']==352366
        if before:
            assert result['counts']=={'graphs':1135,'embeddings':3488}
            assert result['hist']=={'primary absent':3484,'primary present':4}
        else:
            assert result['hits']==[[34439,2],[69529,2]]
            assert result['counts']=={'graphs':2,'embeddings':4}
            assert result['hist']=={'4,4,4,4,4,4':4} and result['copyCounts']=={'1,1':4}
        print('Prefix',14 if before else 15,result['counts'],result['hist'])

if __name__=='__main__':check(*sys.argv[1:])
