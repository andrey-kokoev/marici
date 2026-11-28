"""Independent controls for the slide bound on three cyclic square quotients."""
from math import gcd

def test(n,k,a,b):
    E={1,n-1,k,n-k};assert a+b*k==n and a*b>0 and (a+b)%2 and gcd(n,k-1)==1 and all((u+v)%n not in E for u in E for v in E)
    def corners(word):
        pos=0;S=set()
        for v in word:assert pos not in S;S.add(pos);pos=(pos+v)%n
        assert pos==0;return S
    w=[1]*a+[k]*b;P=corners(w);w[a-1:a+1]=[k,1];Q=corners(w);assert P-Q=={a} and Q-P=={a-1+k}
    L=a+b;t=L//2;d=next(i for i in range(1,n) if i*(k-1)%n in E);bound=d*n*t//(1+d*L)
    best=[];N=[sum(1<<((v+j)%n) for j in E) for v in range(n)]
    def visit(pool,S):
        nonlocal best
        if len(S)>len(best):best=S
        while len(S)+pool.bit_count()>len(best):
            bit=pool&-pool;pool^=bit;i=bit.bit_length()-1;visit(pool&~N[i],S+[i])
    visit((1<<n)-1,[]);assert len(best)<=bound;print(n,k,L,d,'single window',n*t//L,'slide',bound,'alpha',len(best),'example',best)
for args in [(13,5,3,2),(19,4,3,4),(29,7,8,3)]:test(*args)
