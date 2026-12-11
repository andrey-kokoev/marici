"""Partition by the single y-hit; only its old trace is named."""
from search_two_y_sectors import matrix,base,row_masks,formula,constraints,find_cover,blocker,Solver


def frame(np):
    f=matrix(base()[0]);f[7,14]=False
    for j in range(15,23):f[14,j]=j==15;f[13,j]=16<=j<16+np
    return f


def types(f):
    g=[{j for j in range(15) if i!=j and f[tuple(sorted((i,j)))]} for i in range(15)]
    return sorted(r for r in row_masks(g) if r>>13==2)


def prep(np,idx):
    f=frame(np);r=types(f)[idx];f.update({(i,15):bool(r>>i&1) for i in range(13)})
    C,I,D=formula(f);a=max(abs(i) for c in C for i in c)
    for j in range(16,22):
        if j==15+np:continue
        g=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(g+[-u,v]);a+=1;C.extend([g+[u,v,a],g+[-u,-v,a]]);g=[-a]
    L=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and w[1]<15];return f,C,I,a,L


def run(np,idx,steps=100,budget=60000):
    f,C,I,a,L=prep(np,idx);proof=[]
    with Solver(name='cadical195',bootstrap_with=C) as s:
        for k in range(steps):
            s.conf_budget(budget);z=s.solve_limited()
            if not z:return z,proof
            m=set(s.get_model());F={**f,**{e:i in m for e,i in I.items()}};t=find_cover(F)
            if not t:
                print('COUNTEREXAMPLE',[tuple(i for i in range(j) if F[i,j]) for j in range(15,23)],flush=True);return True,proof
            cs,a=blocker(t,f,I,a,L);s.append_formula(cs);proof.append(t)
    return 'incomplete',proof
