"""Compare four blade address proposals before fitting any signs. Unit blades in
increasing generator order, Cl(4,0). Moving slots is passive reindexing; also
check whether reversal of graph labels actually reverses the weighted readings."""
from itertools import combinations
from pathlib import Path
from ramsey_r36_cl4_full_product import audit

def measure(f):
    adjacent=[(x^y).bit_count() for x,y in zip(f,f[1:])];masks={a^b for a,b in zip(f,f[::-1])}
    print('distinct',len(set(f)),'single-generator steps',adjacent.count(1),'reverse masks',masks)
    if len(set(f))!=16 or len(masks)!=1:return
    B,=masks;unit=[int(k==B) for k in range(16)];good=0
    for i in range(16):
        x=[int(k==f[i]) for k in range(16)];one=audit(x,unit);two=audit(one,unit)
        assert two==x and abs(one[f[15-i]])==1;good+=one[f[15-i]]==1
    print('positive signs under one right multiplication:',good)

def profile(edges):
 return [sum(b-a for a,b in edges if a==i) for i in range(16)],[sum(a+1 for a,b in edges if b-a==d) for d in range(1,17)]
if __name__=='__main__':
 f1=list(range(8))+[15^m for m in reversed(range(8))];assert f1==list(range(16))
 for name,f in [('reversal-paired',f1),('corners: barycentric weight > 1/2 on AB',[sum((v*2>15)<<i for i,v in enumerate([15-s,s,0,0])) for s in range(16)]),('Gray',[s^(s>>1) for s in range(16)]),('binary',list(range(16)))]:print(name);measure(f)
 records=(Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6').read_text().splitlines();hits=[0,0];count=0
 for rec in records:
    b=''.join(f'{ord(c)-63:06b}' for c in rec[1:]);E={(i,j) for i,j in combinations(range(17),2) if b[j*(j-1)//2+i]=='1'};orig=profile(E);rev=profile({(16-j,16-i) for i,j in E});hits=[h+(v==u[::-1]) for h,u,v in zip(hits,orig,rev)];count+=1
 print('graph reversal equals slot reversal: L, R',hits,'out of',count)
