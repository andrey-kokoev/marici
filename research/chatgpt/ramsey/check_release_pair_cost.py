"""Compare minimum individual release to the total omission cost of a
legal pair. Condition on each minimum mask in turn; keep the rest free."""
from itertools import combinations as K
from pysat.card import CardEnc,EncType
from check_minimum_release_batches import problem,run

def audit(via):
    g=run(via,False);F=sorted(set.intersection(*g[24:]));s,v=problem(g,1)
    with s:
        for d in range(len(F)+1):
            masks=[q for q in K(F,d) if s.solve(assumptions=[v[u,28]*(-1 if u in q else 1) for u in F])];
            if masks:break
    pending={None,*masks};print(via,'individual minimum',d,flush=True)
    for budget in range(2*d+1,2*len(F)+1):
        s,v=problem(g,2);new=(28,29);best={}
        with s:
            s.append_formula(CardEnc.atmost([-v[i,j] for i in F for j in new],budget,top_id=max(v.values()),encoding=EncType.seqcounter).clauses)
            for mask in list(pending):
                a=[] if mask is None else [v[u,28]*(-1 if u in mask else 1) for u in F]
                if s.solve(assumptions=a):
                    z=set(s.get_model());loss=[tuple(u for u in F if v[u,j] not in z) for j in new];assert sum(map(len,loss))==budget;best[mask]=loss
                    assert all(len({(j in g[i]) if j<28 else v[i,j] in z for i,j in K(q,2)})==2 for q in K(range(30),5))
        print('budget',budget,'newly feasible',len(best),'min masks',[masks.index(q) for q in masks if q in best],'unrestricted example',best.get(None),flush=True);pending-=best.keys()
        if not pending:break
if __name__=='__main__':
    for via in ((3,5),(4,4)):audit(via)
