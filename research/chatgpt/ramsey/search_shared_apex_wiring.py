"""Try a common labeled tail on the two fixed 24-vertex inputs."""
from check_shared_apex_rows import K,initial_pair,two_arm_step,run
from pysat.solvers import Solver

def search(hosts,n,red,budget):
    # 31-n-24 apex copies. Each hits the old 24 and misses every other new vertex.
    a=7-n;cs=set()
    for b in (False,True):
        for k in range(1,min(5,n)+1):
            for js in K(range(n),k):
                if not all((e in red)==b for e in K(js,2)):continue
                if not b and k+a>=5:return False,[]
                for q in K(range(24),5-k):
                    if any(all(g[e]==b for e in K(q,2)) for g in hosts):
                        cs.add(tuple((1-2*b)*(1+i+24*j) for j in js for i in q))
    with Solver(name='cadical195',bootstrap_with=sorted(cs)) as s:
        s.conf_budget(budget);z=s.solve_limited()
        if not z:return z,[]
        m=set(s.get_model());rows=[tuple(i for i in range(24) if 1+i+24*j in m) for j in range(n)]
    for old in hosts:
        g=old.copy();start=24+a
        for j in range(24,31):
            for i in range(j):g[i,j]=(i<24 if j<start else i in rows[j-start] if i<24 else (i-start,j-start) in red)
        assert all(len({g[e] for e in K(q,2)})==2 for q in K(range(31),5))
    return True,rows

if __name__=='__main__':
    p,_=two_arm_step(initial_pair());hosts=[run(p,(0,1),v)[1] for v in ((3,5),(4,4))];n=5;es=set(K(range(n),2));cycle={(0,1),(1,2),(2,3),(3,4),(0,4)}
    for red in (cycle,es-{(0,1),(2,3)},es-{(0,1)},cycle|{(0,2)},cycle|{(0,2),(1,3)}):
        z,rows=search(hosts,n,red,40000);print(sorted(red),z,rows,flush=True)
        if z:break
