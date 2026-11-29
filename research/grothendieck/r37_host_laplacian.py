"""Parent-native symmetric tensor in the six-dimensional sum-zero plane. Integers; no clause-factor spaces. Compare trace readout against direct triples on samples including equal-degree obstruction."""
from itertools import combinations,permutations
from random import Random
V=range(7);pairs=list(combinations(V,2))
def read(edges):
    L=[[0]*7 for i in V]
    for i,j in edges:L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
    assert all(sum(r)==0 for r in L);d=[L[i][i] for i in V];m=sum(d)//2
    tr3=sum(L[i][j]*L[j][k]*L[k][i] for i in V for j in V for k in V)
    t6=sum(x**3+3*x*x for x in d)-tr3
    assert t6==6*sum(all(e in edges for e in combinations(q,2)) for q in combinations(V,3));return m,t6//6,tuple(d)
if __name__=='__main__':
 def cycle(v):return {tuple(sorted((v[i-1],v[i]))) for i in range(len(v))}
 a=cycle(list(V));b=cycle([0,1,2])|cycle([3,4,5,6]);print('C7 and C3+C4',read(a),read(b));assert read(a)[2]==read(b)[2] and read(a)[:2]==(7,0) and read(b)[:2]==(7,1)
 rand=Random(317);inputs=[set(),set(pairs)]+[{e for e in pairs if rand.getrandbits(1)} for _ in range(2000)]
 for E in inputs:
    m,t,_=read(E);p=list(V);rand.shuffle(p);assert read({tuple(sorted((p[i],p[j]))) for i,j in E})[:2]==(m,t)
 print('trace identity and relabeling verified on',len(inputs),'inputs')
