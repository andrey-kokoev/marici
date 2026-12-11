"""Exact upper bound and all four three-test exceptions in the 2+2 case.
--generate emits the small candidate menus; correctness uses only --proof.
Run with python-sat and the release drat-checker (see two_two_minimum.md).
"""
import json
from pathlib import Path
from search_two_y_sectors import frame,ypairs,formula,sort_groups,pins,prep,blocker,omit_four,run,combinations
from check_split_first import host,TRIALS,constraints,legal
from check_companion_side_growth import implications
from check_preparation_rigidity import certified_unsat
from check_spine_four import certified_drat

SECTORS=(1,17,28,29,49,65,84,90,99,109,111,117,134,137,144,151,154,165,181,187,197)
PATH=Path(__file__).with_name('two_two_cover_menus.json')


def generate():
    pairs=ypairs(frame());out={}
    for k in SECTORS:
        z,tests=run(pairs[k],exclude=k==134)
        assert z is False and all(len(t)==2 for t in tests);out[str(k)]=tests
    PATH.write_text('{\n'+',\n'.join(f'  "{k}":'+json.dumps(v,separators=(',',':')) for k,v in out.items())+'\n}\n')


def check_four():
    # Check the actual lower and upper bound, not just which matrices
    # were excluded from the search. No SAT model is used here.
    for a in (False,True):
        for b in (False,True):
            f=host();f[9,20]=a;f[18,22]=b;legal(f,23)
            u=23;E=[(i,u) for i in range(u)];ds=[]
            for r in TRIALS:
                ds.append({q for cl,q in constraints(range(24),{**f,**{e:e[0] in r for e in E}})})
            assert all(d and all(q[1]>=15 and q[-1]==u for q in d) for d in ds)
            assert all(x.isdisjoint(y) for x,y in combinations(ds,2))
            tests=[(1,16,19,u),(12,15,20,u),(13,15,16,21,u)]
            assert all(q in d for q,d in zip(tests,ds))
            C=[c for c in constraints(range(24),f) if c[1][1]<15];known={}
            for i in (13,21):
                assert implications(C,E,{**known,(i,u):True}) is None;known[i,u]=False
            for j,ends in [(15,(12,20)),(16,(1,19))]:
                for i in ends:assert implications(C,E,{**known,(j,u):True,(i,u):False}) is None
            print('9--20',a,'18--22',b,'disjoint failure counts',list(map(len,ds)))


def check_proof(global_step=True,branches=True):
    f=frame();P=ypairs(f);assert len(P)==212;menus=json.loads(PATH.read_text());assert set(map(int,menus))==set(SECTORS)
    if global_step:
        C,I,D=formula(f);sort_groups(C,I,max(abs(i) for c in C for i in c))
        for k in SECTORS:C.append([-l for l in pins(I,P[k])])
        certified_drat(C)
    if branches:
        total=0
        for k in SECTORS:
            f,C,I,a,L=prep(P[k]);
            if k==134:C.append(omit_four(f,I))
            for t in menus[str(k)]:
                assert len(t)==2 and all(len(q) in (3,4) and q==sorted(set(q)) and 0<=q[0]<q[-1]<23 for q in t)
                cs,a=blocker(t,f,I,a,L);C.extend(cs)
            n=certified_unsat(C);total+=n;print('sector',k,'checked additions',n,flush=True)
        print('total RUP additions',total)

if __name__=='__main__':
    import sys
    if '--generate' in sys.argv:generate()
    check_four()
    if '--proof' in sys.argv or '--branches' in sys.argv:check_proof('--proof' in sys.argv)
