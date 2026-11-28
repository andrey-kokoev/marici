"""Two path halves, each length <=8. Predict alpha>=7 and triangle from parent incidence only. Compare with independently built child."""
from itertools import combinations
from collections import Counter
from r37_unmarked_path_gate import S,P,parents,verdict

def wedge(X,Y):
    Z={}
    for a,u in X.items():
        for b,v in Y.items():
            if a&b:continue
            m=a;s=0
            while m:
                bit=m&-m;s+=(b&(bit-1)).bit_count();m-=bit
            k=a|b;Z[k]=Z.get(k,0)+(-1 if s%2 else 1)*u*v
    return {k:v for k,v in Z.items() if v}

def capacities():
    V=[{1<<j:t**j for j in range(8) if t**j} for t in range(9)];bl=[wedge(x,y) for x,y in zip(V,V[1:])];C=[]
    for m in range(256):
        B={};power={0:1};k=0
        for i,b in enumerate(bl):
            if m>>i&1:
                for key,v in b.items():B[key]=B.get(key,0)+v
        while power and k<4:
            power=wedge(power,B)
            if power:k+=1;assert power.get((1<<(2*k))-1,0)>0
        greedy=[]
        for i in range(8):
            if m>>i&1 and (not greedy or i>greedy[-1]+1):greedy.append(i)
        assert k==len(greedy);C.append(k)
    return C

def predict(c,g,m,C):
    triangle=bool(c>>P.index(m)&1 or any({g-1,g}.intersection(S[i]) for i in m));best=0
    for mask in range(32):
        U=[i for i in range(5) if mask>>i&1]
        if any(c>>P.index(pair)&1 for pair in combinations(U,2)):continue
        free=511
        for i in U:
            for j in S[i]:free&=~(1<<j)
        for new in (0,1):
            if new and set(U).intersection(m):continue
            f=free & ~(3<<(g-1)) if new else free
            L=f&((1<<g)-1);R=f>>g
            best=max(best,len(U)+new+C[L]+C[R])
    return triangle,best
if __name__=='__main__':
    C=capacities();counts=Counter();kinds=Counter()
    for c in parents:
        for g in range(1,9):
            for m in P:
                tri,alpha=predict(c,g,m,C);bad=tri or alpha>=7
                assert bad==verdict(c,g,m);counts[bad]+=1;kinds[bool(tri),alpha>=7]+=1
    print('capacity masks',len(C),'illegal?',counts,'(triangle, seven)',kinds)
    for c,g in ((352,4),(224,1)):print(c,g,predict(c,g,(3,4),C))
