"""Two hits at y and at most one hit at p. x=23 is left free.
Menus are generated candidates; each menu is independently checked.
"""
import json
from pathlib import Path
from search_two_y_sectors import frame,ypairs,pins,sort_groups,prep,blocker,run,formula
from check_spine_four import certified_drat
from check_preparation_rigidity import certified_unsat

SECTORS={0:[32,56,57,106,109,114,156,164],1:[6,24,30,33,38,49,51,57,59,62,63,65,67,72,84,88,89,90,99,100,102,104,106,108,109,111,112,113,114,122,132,134,144,154,155,156,165,168,169,170,178,182,186,197,199]}

def path(n):return Path(__file__).with_name(f'two_y_{n}_p_menus.json')

def generate(n):
    P=ypairs(frame(n));out={}
    for k in SECTORS[n]:
        z,ts=run(P[k],steps=100,budget=200000,p_hits=n)
        print(n,k,z,len(ts),max(map(len,ts),default=0),flush=True)
        if z is not False:break
        out[str(k)]=ts
    if len(out)==len(SECTORS[n]):path(n).write_text('{\n'+',\n'.join(f'  "{k}":'+json.dumps(v,separators=(',',':')) for k,v in out.items())+'\n}\n')

def global_check(n):
    f=frame(n);P=ypairs(f);C,I,D=formula(f);sort_groups(C,I,max(abs(i) for c in C for i in c),n)
    C.extend([[-l for l in pins(I,P[k])] for k in SECTORS[n]]);return certified_drat(C)

def branches(n):
    P=ypairs(frame(n));M=json.loads(path(n).read_text());assert set(map(int,M))==set(SECTORS[n]);total=0
    for k in SECTORS[n]:
        f,C,I,a,L=prep(P[k],n)
        for t in M[str(k)]:
            assert 1<=len(t)<=2 and all(len(q) in (3,4) and q==sorted(set(q)) and 0<=q[0]<q[-1]<23 for q in t)
            cs,a=blocker(t,f,I,a,L);C.extend(cs)
        z=certified_unsat(C);print(k,z,flush=True);total+=z
    print('RUP total',total,flush=True)

if __name__=='__main__':
    import sys
    n=int(sys.argv[1]);{'generate':generate,'global':global_check,'branches':branches}[sys.argv[2]](n)
