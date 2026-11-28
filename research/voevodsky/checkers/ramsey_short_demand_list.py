"""Try to disprove short certificates with verified degree-exact rivals. Shrink a sufficient list using incremental SAT. An UNSAT subset is replayed separately; failure to reach 26 is not a lower bound."""
from ramsey_coverage_alone import D,json,model
from pysat.solvers import Solver
from itertools import combinations
from collections import Counter

def run_one(c):
    g=c['core'];rs,miss,adj=model(g);n=len(rs);ids=list(range(1,n+1));real=c['coverage']['families'][0]['rows'];target=[rs.index(s) for s in real];clauses=[];top=n
    # Bidirectional unary prefix counts truncated at d, also forbid d+1. Exact integer degrees imply exactly eight rows by summation.
    def exact(lits,d):
        nonlocal top
        prev=[]
        for x in lits:
            curr=[]
            for t in range(min(d,len(prev)+1)):
                top+=1;y=top;curr.append(y);a=prev[t] if t<len(prev) else None;b=prev[t-1] if t else None
                if a:clauses.append([-a,y])
                clauses.append(([-b] if b else [])+[-x,y]);clauses.append([-y]+([a] if a else [])+[x]);
                if b:clauses.append([-y]+([a] if a else [])+[b])
            if len(prev)==d:clauses.append([-prev[-1],-x])
            prev=curr
        clauses.append([prev[-1]])
    for v in range(26):exact([i for i,s in zip(ids,rs) if s>>v&1],8-g[v].bit_count())
    clauses.append([-ids[j] for j in target]);sels=[]
    for q in rs:
        top+=1;sel=top;sels.append(sel);prev=None
        for i,s in zip(ids,rs):
            if s&q:continue
            top+=1;t=top;clauses.append([-i,t]);
            if prev:clauses.extend([[-prev,t],[-sel,-prev,-i]])
            prev=t
    # Start with protected witnesses and use a high-conflict budget for each list check.
    tested=[];best=None;trades=[];pool=set(rs)
    for a,b in combinations(real,2):
        common=a&b;u=a|b;keep=[s for s in real if s not in (a,b)]
        for s in rs:
            t=(u^s)|common
            if s<t and s&u==s and s&common==common and t in pool and s not in real and t not in real:
                rr=keep+[s,t];assert len(set(rr))==8 and all(sum(q>>v&1 for q in rr)==8-g[v].bit_count() for v in range(26));trades.append(rr)
    def query(sol,subset,limit):
        sol.conf_budget(limit);r=sol.solve_limited(assumptions=[sels[j] for j in subset]);
        if r is True:
            mdl=set(sol.get_model());rr=[s for i,s in zip(ids,rs) if i in mdl];assert len(rr)==8 and set(rr)!=set(real) and all(sum(s>>v&1 for s in rr)==8-g[v].bit_count() for v in range(26));viol=sum(1<<j for j,q in enumerate(rs) if sum(not s&q for s in rr)>=2);assert viol and all(not viol>>j&1 for j in subset);return 'rival',rr
        if r is False:return 'sufficient',[sels.index(i) for i in sol.get_core()]
        return 'budget',None
    with Solver(name='cadical195',bootstrap_with=clauses) as sol:
        for name,sub in [('most_rows_miss',sorted(range(n),key=lambda j:(-miss[j].bit_count(),j))[:26]),('least_contact_budget',sorted(range(n),key=lambda j:(sum(8-g[v].bit_count() for v in range(26) if rs[j]>>v&1),j))[:26])]:
            surviving=[rr for rr in trades if all(sum(not s&rs[j] for s in rr)<=1 for j in sub)];assert surviving;tested.append(dict(rule=name,list=[rs[j] for j in sub],status='rival',two_row_rivals=len(surviving),witness=surviving[0]));print(name,len(surviving),flush=True)
        typ,core=query(sol,list(range(n)),20000);print('all',typ,len(core or []),flush=True)
        if typ=='sufficient':
            best=core;step=max(1,len(best)//3);calls=0
            while len(best)>26 and calls<45:
                changed=False
                for i in range(0,len(best),step):
                    t,new=query(sol,best[:i]+best[i+step:],3000);calls+=1
                    if t=='sufficient':best=new;changed=True;break
                if not changed:
                    if step==1:break
                    step=max(1,step//2)
            print('sufficient',len(best),'calls',calls,flush=True)
    if best is not None:
        with Solver(name='cadical195',bootstrap_with=clauses) as clean:assert not clean.solve(assumptions=[sels[j] for j in best])
        assert all(sum(not s&rs[j] for s in real)<=1 for j in best)
    return dict(record=c['record'],trials=tested,sufficient_list=None if best is None else [rs[j] for j in best])
if __name__=='__main__':
    T=D.parent;src=json.loads((T/'ramsey_degree_exact_families.json').read_text());out=[]
    for c in src:
        if c['completes']:
            out.append(run_one(c));(T/'ramsey_short_demand_list.json').write_text(json.dumps(out,indent=1)+'\n')
