"""Find candidate simultaneous unit-distance coordinates. A fit is not a proof."""
from itertools import combinations
from check_local_square_double_return_36 import forward


def carrier():
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)};t=None
    for _ in range(3):g,t=forward(g,(0,1),t)
    return g


def probe():
    import numpy as np
    from scipy.optimize import least_squares
    from scipy.linalg import qr
    g=carrier();edges=[(i,j) for i,j in combinations(g,2) if j in g[i]]
    u,v=np.array(edges).T;ix=np.arange(len(u));d=len(g)*3
    def fun(z):
        a=z.reshape(-1,3);b=a[u]-a[v];return np.sum(b*b,axis=1)-1
    def jac(z):
        a=z.reshape(-1,3);b=2*(a[u]-a[v]);J=np.zeros((len(u),len(g),3));J[ix,u]=b;J[ix,v]=-b;return J.reshape(-1,d)
    rng=np.random.default_rng(22)
    for i in range(30):
        z=least_squares(fun,rng.normal(size=d),jac=jac,method='trf',gtol=1e-13,max_nfev=400).x
        p=z.reshape(-1,3); ds=[sum((p[a]-p[b])**2) for a,b in combinations(g,2) if b not in g[a]]
        J=jac(z); cols=qr(J,pivoting=True,mode='economic')[2][:len(u)]
        err=max(abs(fun(z)));gap=min(abs(t-1) for t in ds);sep=min(ds)
        if err<1e-8 and min(gap,sep)>1e-5 and np.linalg.cond(J[:,cols])<1e6:
            print('fit',i,err,gap,sep,'condition',np.linalg.cond(J[:,cols]));return z,cols
    raise ValueError('no regular separated fit')

if __name__=='__main__':probe()
