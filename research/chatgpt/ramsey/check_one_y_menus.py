"""Proof by old trace of the unique hit at y. Discovery is bounded; only
completed and verified menus are certificates. --generate may be resumed."""
import sys,json
from pathlib import Path
from search_one_y import frame,types,run,prep,blocker
from check_preparation_rigidity import certified_unsat


def path(n):return Path(__file__).with_name(f'one_y_{n}_p_menus.json')

def dump(p,x):p.write_text('{\n'+',\n'.join(f'  "{k}":'+json.dumps(v,separators=(',',':')) for k,v in sorted(x.items(),key=lambda kv:int(kv[0])))+'\n}\n')

def generate(n,indices=None):
    p=path(n);M=json.loads(p.read_text()) if p.exists() else {};indices=range(41) if indices is None else indices
    for j in indices:
        if str(j) in M:continue
        z,c=run(n,j,steps=120,budget=200000);print(n,j,z,len(c),max(map(len,c),default=0),flush=True)
        if z is True:return
        if z is False:M[str(j)]=c;dump(p,M)

def verify(n,indices=None,split=False):
    M=json.loads(path(n).read_text());T=types(frame(n));assert len(T)==41 and set(map(int,M))==set(range(len(T)));total=0
    for j in (range(len(T)) if indices is None else indices):
        f,C,I,a,L=prep(n,j)
        for t in M[str(j)]:
            assert 1<=len(t)<=(2 if n==0 else 3) and all(len(q) in (3,4) and q==sorted(set(q)) and 0<=q[0]<q[-1]<23 for q in t)
            cs,a=blocker(t,f,I,a,L);C.extend(cs)
        if split:
            group=list(range(16+n,23));z=0
            # These vertices are named in increasing lexicographic order.
            # Their first old bit is a run of misses followed by hits.
            for m in range(len(group)+1):
                z+=certified_unsat(C+[[I[0,k]*(1 if i<m else -1)] for i,k in enumerate(reversed(group))])
        else:z=certified_unsat(C)
        print(j,z,flush=True);total+=z
    print('RUP additions for checked sectors',total)

if __name__=='__main__':
    n=int(sys.argv[1]);generate(n,list(map(int,sys.argv[3:])) or None) if '--generate' in sys.argv else verify(n,[int(v) for v in sys.argv[2:] if v!='--split'] or None,'--split' in sys.argv)
