from r36_full_builder import *
def sites(m):return [i for i in range(16) if m>>i&1]
def unit(a,F,R,B):
 trace=[]
 while True:
    if R&B:return 'reject',R,B,trace
    U=[(q,q&~B) for q in F if not q&R]
    if not U:return 'build',R,B,trace
    if any(not u for q,u in U):return 'reject',R,B,trace+[('empty',sites(next(q for q,u in U if not u)))]
    pair=next(((q,u) for q,u in U if not u&(u-1)),None)
    if pair is None:return 'stall',R,B,trace
    q,u=pair;R|=u;B|=a[u.bit_length()-1];trace.append(('red',sites(u),sites(q)))
def test(a,F):
 R=0;B=sum(1<<i for i,N in enumerate(a) if N.bit_count()>=5);logs=[]
 while True:
    st,R,B,t=unit(a,F,R,B)
    if st!='stall':return st,R,logs
    for i in sites(65535^(R|B)):
        b=1<<i;red=unit(a,F,R|b,B|a[i]);blue=unit(a,F,R,B|b)
        if red[0]==blue[0]=='reject':return 'reject',R,logs
        if red[0]=='reject':B|=b;logs.append(('blue',i,red[3]));break
        if blue[0]=='reject':R|=b;B|=a[i];logs.append(('red',i,blue[3]));break
    else:return 'stall',R,logs
if __name__=='__main__':
 C=Counter()
 for idx,line in enumerate(gzip.open(p,'rt')):
    a=[0]*16;bits=''.join(f'{ord(c)-63:06b}' for c in line.strip()[1:]);
    for b,(i,j) in zip(bits,((i,j) for j in range(16) for i in range(j))):
        if b=='1':a[i]|=1<<j;a[j]|=1<<i
    F=threes(a);s,r=builder(a,F)
    if s!='stall':continue
    st,R,logs=test(a,F);L=predict(a)[0];assert st!='reject' or not L;assert st!='build' or R==reduce(and_,L)
    C[st,bool(L)]+=1
    if L:print(idx,sites(r),st,sites(R),logs, 'previously blue',sites(sum(1<<i for i,N in enumerate(a) if N.bit_count()>=5)|reduce(int.__or__,[a[i] for i in sites(r)],0)))
 print(C)
