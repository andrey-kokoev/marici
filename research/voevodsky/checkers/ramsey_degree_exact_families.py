"""Test the 3 degree-exact claims on the frozen six labeled cores. Generate from adjacency only. LP/MIP produces witness candidates; exact integer/rational replay is required. Independent full seven-coverage enumeration uses bitsets only."""
from ramsey_row_cut_tests import sets,D,json,check
from fractions import Fraction
from math import lcm
import numpy as np
from scipy.optimize import linprog,milp,Bounds,LinearConstraint

def matrix(g,rows):return np.array([[int(s>>i&1) for s in rows] for i in range(26)]+[[1]*len(rows)],dtype=int),np.array([8-v.bit_count() for v in g]+[8],dtype=int)

def degree_ok(g,rr):return len(set(rr))==len(rr)==8 and all(s.bit_count()==7 and all(not s&v for i,v in enumerate(g) if s>>i&1) for s in rr) and all(sum(s>>i&1 for s in rr)==8-v.bit_count() for i,v in enumerate(g))

def integral(g,rows,A,b):
    constraints=[LinearConstraint(A,b,b)];out=[]
    for _ in range(2):
        res=milp(np.zeros(len(rows)),integrality=np.ones(len(rows)),bounds=Bounds(0,1),constraints=constraints,options=dict(time_limit=25));
        if res.x is None:break
        ids=np.flatnonzero(res.x>0.5);rr=[rows[j] for j in ids];assert degree_ok(g,rr) and rr not in out;out.append(rr);exclude=np.zeros(len(rows));exclude[ids]=1;constraints.append(LinearConstraint(exclude,-np.inf,7))
    return out

def fractional(rows,A,b):
    n=len(rows);r=linprog(np.zeros(n),A_eq=A,b_eq=b,bounds=(0,1),method='highs');
    if r.success:
        from sympy import Matrix
        from scipy.linalg import qr
        x=r.x;one=np.flatnonzero(x>1-1e-7);free=np.flatnonzero((x>1e-7)&(x<1-1e-7));w={int(j):Fraction(1) for j in one}
        if len(free):
            M=A[:,free];p=qr(M.T,pivoting=True,mode='economic')[2][:len(free)];v=Matrix(M[p].tolist()).inv()*Matrix((b-A[:,one].sum(axis=1))[p].tolist());w.update((int(i),Fraction(int(t.p),int(t.q))) for i,t in zip(free,v))
        assert all(0<=v<=1 for v in w.values()) and all(sum(int(row[j])*v for j,v in w.items())==int(k) for row,k in zip(A,b));return dict(status='feasible',weights=[[rows[j],str(v)] for j,v in w.items() if v])
    assert r.status==2
    # Separate b from the zonotope A[0,1]^n, then verify separator against all rows in exact arithmetic.
    from scipy.sparse import hstack,eye,csr_matrix
    p=linprog(np.r_[-b,np.ones(n)],A_ub=hstack([csr_matrix(A.T),-eye(n)]),b_ub=np.zeros(n),bounds=[(-1,1)]*len(b)+[(0,None)]*n,method='highs');assert p.success;y=np.rint(p.x[:len(b)]*10**6).astype('int64');score=int(y@b);bound=int(np.maximum(y@A,0).sum());assert score>bound;return dict(status='infeasible',separator=y.tolist(),required=score,maximum=bound)

def blue_nine(g,rr):
    # Any new blue nine must use ports. The core has no blue eight, so including the root is impossible.
    from itertools import combinations
    for k in range(2,9):
        candidates=sets(g,9-k)
        for ids in combinations(range(8),k):
            union=0
            for i in ids:union|=rr[i]
            q=next((s for s in candidates if not s&union),None)
            if q is not None:return dict(ports=ids,core_mask=q)
    return None

def coverage(g,rows):
    miss=[sum(1<<j for j,q in enumerate(rows) if not s&q) for s in rows];adj=[sum(1<<j for j in range(i+1,len(rows)) if not m&miss[j]) for i,m in enumerate(miss)];ans=[];needs=[8-v.bit_count() for v in g];nodes=0
    def rec(opts,rr,d):
        nonlocal nodes;nodes+=1;k=8-len(rr)
        if k==0:
            assert degree_ok(g,rr);h=g[:]+[s|(1<<34) for s in rr]+[255<<26]
            for j,s in enumerate(rr,26):
                for i in range(26):h[i]|=(s>>i&1)<<j
            legal=check(h,(1<<35)-1,3,9);w=None if legal else blue_nine(g,rr);assert legal==(w is None);ans.append(dict(rows=rr,legal=legal,blue_nine=w));return
        must=sum(1<<i for i,v in enumerate(d) if v==k);forbid=sum(1<<i for i,v in enumerate(d) if not v)
        while opts.bit_count()>=k:
            bit=opts&-opts;opts-=bit;j=bit.bit_length()-1;s=rows[j]
            if s&must==must and not s&forbid:rec(opts&adj[j],rr+[s],[v-(s>>i&1) for i,v in enumerate(d)])
    rec((1<<len(rows))-1,[],needs);return dict(nodes=nodes,families=ans)

def nearest_two_row_trade(g,rows,rr):
    from itertools import combinations
    pool=set(rows)
    for i,j in combinations(range(8),2):
        common=rr[i]&rr[j];u=rr[i]|rr[j];keep=[r for k,r in enumerate(rr) if k not in (i,j)]
        for s in rows:
            if s&u!=s or s&common!=common or s in rr:continue
            t=(u^s)|common
            if t==s or t not in pool or t in rr:continue
            fam=keep+[s,t];assert degree_ok(g,fam);q=blue_nine(g,fam);return dict(old=[rr[i],rr[j]],new=[s,t],family=fam,blue_nine=q)

def run():
    T=D.parent;src=json.loads((T/'ramsey_cuts_first_audit.json').read_text());out=[]
    for record in src['runs']:
        for idx,c in enumerate(record['details']):
            g=c['core'];rows=sets(g,7);assert check(g,(1<<26)-1,3,8);A,b=matrix(g,rows);f=fractional(rows,A,b);de=integral(g,rows,A,b);cov=coverage(g,rows);trade=nearest_two_row_trade(g,rows,cov['families'][0]['rows']) if c['completes'] else None;assert bool([m for m in cov['families'] if m['legal']])==c['completes'];print(record['record'],idx,'seven rows',len(rows),'LP',f['status'],'degree witnesses',len(de),'coverage families',len(cov['families']),flush=True);out.append(dict(record=record['record'],core_index=idx,z=c['z'],core=g,completes=c['completes'],row_count=len(rows),fractional=f,degree_witnesses=de,two_row_trade=trade,coverage=cov))
    (T/'ramsey_degree_exact_families.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
