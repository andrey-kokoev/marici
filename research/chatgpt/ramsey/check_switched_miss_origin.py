"""Read the compulsory misses of a switched companion locally. Enumerate
only its omissions on the shared old footprint F, not complete new rows.
Independent SAT check of the predicted masks and the forced miss set."""
from itertools import combinations as K
from check_release_shadow_triangles import rowsolver,run

def audit(via,budget):
    g=run(via,False);F=set.intersection(*g[24:]);V=set(range(28));mono=lambda q,b: all((j in g[i])==b for i,j in K(q,2));ts=[set(t) for t in K(sorted(F),3) if mono(t,True)];qs=[set(q) for q in K(sorted(F),4) if mono(q,False)]
    base=[set(D) for k in range(budget+1) for D in K(sorted(F),k) if all(set(D)&t for t in ts) and not any(q<=set(D) for q in qs)];print(via,'old-footprint candidates',len(base))
    for b in (25,26):
        s,v=rowsolver(g,F,budget);good=[];actual=[];drops=[]
        with s:
            for D in base:
                P=(F-D)|{b};why={i:t for i in V-P if (t:=next((t for t in K(sorted(g[i]&P),3) if mono(t,True)),None)) is not None};M=D|{27}|set(why)
                if not any(mono(q,False) for q in K(sorted(M),4)):
                    good.append(D);drops.append(M)
                    if via==(4,4):print('column',b,'D',sorted(D),'forced outside D+27',[(i,why[i]) for i in sorted(M-D-{27})]);
                if s.solve(assumptions=[v[b]]+[v[i]*(-1 if i in D else 1) for i in F]):actual.append(D)
            forced={i for i in V if not s.solve(assumptions=[v[b],v[i]])}
        print('column',b,'local survivors',len(good),'actual',len(actual),'local misses',sorted(set.intersection(*drops)) if drops else [],'actual misses',sorted(forced) if actual else 'no legal row');assert all(D in good for D in actual)
        if via==(4,4):assert good==actual and set.intersection(*drops)==forced
        if via==(3,5) and b==25:
            # First -> second -> first: the same certificate excludes all three.
            for u,t in [(11,(7,23,25)),(16,(5,6,25)),(18,(2,10,25))]:assert mono((*t,u),True)
            for u in (20,24):assert mono((11,16,18,u),False)
            assert mono((2,6,20,24),True)
            gate={2,5,6,7,10,23};assert gate<=F and [D for D in good if D&gate]==actual
            print('extra obligation: omit at least one of',sorted(gate),'separates',len(good)-len(actual),'failures')
if __name__=='__main__':
    audit((4,4),5);audit((3,5),7)
