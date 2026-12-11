"""Direct certificate on a maximum 24 plus a length-12 orbit and one fixed vertex."""
from itertools import combinations
from check_diagonal_double_twice import bad_cliques

def graph():
    D={1,2,4,8,9};first={2,3,4,5,6,8,10,13,15,18,19,20,22,23,24,26,29,32};t=[(i+2)%24 for i in range(24)]+[24+(i+1)%12 for i in range(12)]+[36];E={};a=0
    for i,j in combinations(range(37),2):
        if j<24:E[i,j]=min(j-i,24-j+i) in D;continue
        if (i,j) in E:continue
        a+=1
        while (i,j) not in E:E[i,j]=a in first;i,j=sorted((t[i],t[j]))
    g=[{j for j in range(37) if i!=j and E[tuple(sorted((i,j)))]} for i in range(37)]
    assert next(bad_cliques(g,5),None) is None
    core=[r&set(range(24)) for r in g[:24]];assert not any(q[1] in core[q[0]] for q in bad_cliques(core,4))
    return g

if __name__=='__main__':print('verified',len(graph()))
