"""Read a common miss set from a single switched companion, independently
of the first candidate. Project its old second triples back onto reachable
first rows. No pair-of-rows formula is used in constructing this filter."""
from check_minimum_release_batches import problem,run
from pysat.card import CardEnc,EncType
from itertools import combinations as K

def rowsolver(g,F,budget):
    s,v=problem(g,1);s.append_formula(CardEnc.atmost([-v[i,28] for i in F],budget,top_id=max(v.values()),encoding=EncType.seqcounter).clauses);return s,{i:v[i,28] for i in range(28)}

def run_test(via,budget):
    g=run(via,False);V=set(range(28));F=set.intersection(*g[24:]);s,v=rowsolver(g,F,budget+1)
    with s:
        s.add_clause([v[25],v[26]]);assert s.solve();M={i for i in V if not s.solve(assumptions=[v[i]])}
    triples=[t for t in K(sorted(M),3) if all(j not in g[i] for i,j in K(t,2))];print(via,'switched misses',sorted(M),'triples',triples)
    s,v=rowsolver(g,F,budget)
    with s:
        forced_miss={i for i in V if not s.solve(assumptions=[v[i]])};clauses=[]
        for q in triples:
            rem=set(q)-forced_miss
            if s.solve(assumptions=[-v[i] for i in rem]):clauses.append(rem)
        print('after first-row units',sorted(set(tuple(sorted(q)) for q in clauses)));reduced=[]
        for q in clauses:
            # Delete one literal if the remaining misses force it missed in every legal first row.
            t=set(q)
            for i in sorted(q):
                if not s.solve(assumptions=[v[i]]+[-v[j] for j in t-{i}]):t.remove(i)
            reduced.append(t)
        antichain=sorted(set(tuple(sorted(q)) for q in reduced if not any(r<q for r in reduced)));print('minimal clauses',antichain)
        counts=[0,0];
        while s.solve():
            z=set(s.get_model());r={i for i in V if v[i] in z};s.add_clause([(-v[i] if i in r else v[i]) for i in V]);ok=all(r.intersection(q) for q in antichain);assert ok==all(r.intersection(q) for q in triples);counts[ok]+=1
        print('reject/pass',counts)
if __name__=='__main__':
    run_test((4,4),4);run_test((3,5),6)
