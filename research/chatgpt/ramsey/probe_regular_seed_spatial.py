"""Numerical discovery only. Freeze a regular unit pentagon and fit the later vertices."""
from itertools import combinations
from probe_spatial_witness_fit import carrier


def find(restarts=80):
    import numpy as np
    from scipy.optimize import least_squares
    from scipy.linalg import qr
    g=carrier(); E=[(i,j) for i,j in combinations(g,2) if j in g[i] and j>=5];u,v=np.array(E).T
    ang=np.arange(5)*2*np.pi/5;seed=np.c_[np.cos(ang),np.sin(ang),np.zeros(5)]/(2*np.sin(np.pi/5))
    non=np.array([(i,j) for i,j in combinations(g,2) if j not in g[i]]).T
    def pts(x):return np.vstack((seed,x.reshape(-1,3)))
    def fun(x):
        p=pts(x);return ((p[u]-p[v])**2).sum(1)-1
    def jac(x):
        p=pts(x);t=2*(p[u]-p[v]);J=np.zeros((len(E),len(g),3));I=np.arange(len(E));J[I,u]=t;J[I,v]=-t;return J[:,5:].reshape(len(E),-1)
    rng=np.random.default_rng(104)
    for i in range(restarts):
        z=least_squares(fun,rng.normal(size=36),jac=jac,gtol=1e-12,max_nfev=500).x
        p=pts(z);ds=((p[non[0]]-p[non[1]])**2).sum(1);err=max(abs(fun(z)))
        if err>1e-7 or min(ds.min(),abs(ds-1).min())<1e-5:continue
        cols=qr(jac(z),pivoting=True,mode='economic')[2][:len(E)]
        if np.linalg.cond(jac(z)[:,cols])>1e6:continue
        for _ in range(4):z[cols]-=np.linalg.solve(jac(z)[:,cols],fun(z))
        print('fit',i,'error',max(abs(fun(z))),'min separation squared',ds.min(),'min squared gap',abs(ds-1).min(),flush=True)
        return np.rint(1e12*pts(z)).astype('int64').tolist(),(cols+15).tolist()
    raise ValueError('no regular separated fit in budget')

if __name__=='__main__':print(find())
