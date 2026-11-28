"""Sixteen-site catalogue: prospective no-branch builder vs exact attachment oracle."""
import gzip
from pathlib import Path
from r36_blind_attachment import predict,reduce,and_,Counter
p=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/r36_16.g6.gz'
def threes(a):
 assert not any(a[i]&a[j] for i in range(16) for j in range(i) if a[i]>>j&1)
 F=[]
 def rec(av,s):
    if s.bit_count()==5:assert not av;F.append(s);return
    while av:
        b=av&-av;av^=b;rec(av&~a[b.bit_length()-1],s|b)
 rec(65535,0);return F

def builder(a,F):
 mask=sum(1<<i for i in range(16) if a[i].bit_count()>=5);r=0
 while True:
    unmet=[q&~mask for q in F if not q&r];
    if not unmet:return 'build',r
    if 0 in unmet:return 'reject',r
    pick=next((u for u in unmet if not u&(u-1)),0)
    if not pick:return 'stall',r
    r|=pick;mask|=a[pick.bit_length()-1]
if __name__=='__main__':
 hist=Counter();least=Counter();first={}
 for idx,line in enumerate(gzip.open(p,'rt')):
    assert ord(line[0])-63==16;a=[0]*16;bits=''.join(f'{ord(c)-63:06b}' for c in line.strip()[1:]);
    for b,(i,j) in zip(bits,((i,j) for j in range(16) for i in range(j))):
        if b=='1':a[i]|=1<<j;a[j]|=1<<i
    state,r=builder(a,threes(a));L=predict(a)[0];assert state!='build' or r in L;assert state!='reject' or not L;hist[state,len(L)]+=1
    if L:least[reduce(and_,L) in L]+=1
    first.setdefault((state,bool(L)),(idx,[i for i in range(16) if r>>i&1]))
 print(hist,least,first)
