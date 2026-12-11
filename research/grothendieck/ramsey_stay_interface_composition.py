"""Can a one-root-witness message survive a fourth future slot? Demand equal
incoming row size and equal projected constraints on identical named survivors.
Test a particularly narrow new query: support only on original parent labels.
"""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations,product
from ramsey_stay_sandwich import minimal,PARENTS,independent
from ramsey_gain_antichain import extend


def probe(g,old_only,same_degree=True):
    scanned=0;changes=[0,0,0];example=None
    I=independent(g);full=(1<<len(g))-1;M=[x for x in I if x.bit_count()==4];T=[x for x in I if x.bit_count()==3];Y=[x for x in I if x.bit_count()==2];rows=[s for s in I if all(s&m for m in M)]
    def nextgrade(s,three):
        graph=extend(g,s)
        for t in three:graph=extend(graph,t)
        L=independent(graph);a=max(t.bit_count() for t in L);mx=[t for t in L if t.bit_count()==a];assert a==6
        return {v:int(any(not v&t for t in mx)) for v in (I if old_only else L)},mx
    for x,y in product(T,Y):
        D=full^(x|y);outer=minimal(m&D for m in M);groups=defaultdict(list)
        for s in rows:
            if s&y:continue
            tests=minimal(outer+tuple(t&D for t in T if not t&s));
            if 0 not in tests:groups[tests,s.bit_count() if same_degree else -1].append(s)
        A=[t for t in I if t&D==t]
        for (tests,_),ss in groups.items():
            if len(ss)<2:continue
            def accepts(ts):return all(sum(bool(t&z) for t in ts)>=2 for z in tests)
            cells=[ts for ts in combinations_with_replacement(A,3) if accepts(ts)]
            for s,u in combinations(ss,2):
                # Named fourth row v is legal in both. Test whether differences cancel over placements as well.
                totals=[Counter(),Counter()];first=None;legal_ex=None;mass=0
                for ts in cells:
                    w=1 if ts[0]==ts[2] else 3 if len(set(ts))==2 else 6;mass+=w
                    rec=[nextgrade(r,ts) for r in (s,u)]
                    for idx,(sig,mx) in enumerate(rec):
                        for v,inc in sig.items():totals[idx][v.bit_count(),inc]+=w
                    sym=rec[0][0].keys() ^ rec[1][0].keys()
                    if sym and legal_ex is None:
                        v=min(sym,key=lambda v:(v.bit_count(),v));legal_ex=(ts,v,[v in z[0] for z in rec])
                    for v in sorted(rec[0][0].keys() & rec[1][0].keys()):
                        z0,z1=rec[0][0][v],rec[1][0][v]
                        if z0!=z1 and (first is None or v.bit_count()<first[1].bit_count()):
                            missed=[z for z in rec[z1][1] if not z&v];first=(ts,v,(z0,z1),missed[0])
                dif=next((k for k in sorted(totals[0]|totals[1]) if totals[0][k]!=totals[1][k]),None)
                if not mass:continue
                scanned+=1;changes[0]+=bool(first);changes[1]+=bool(dif);changes[2]+=bool(legal_ex)
                if legal_ex and (example is None or (dif and example[-1] is None)):example=(x,y,D,tests,s,u,legal_ex,mass,dif,[z[dif] for z in totals] if dif else None)
                if first and dif:
                    ts,v,gains,wit=first
                    for S,inc in zip((s,u),gains):
                        graph=extend(g,S)
                        for t in ts+(v,):graph=extend(graph,t)
                        assert max(t.bit_count() for t in independent(graph))==6+inc
                    print('x,y,D,tests,S,U',x,y,D,tests,s,u,'triple, fourth, gains, missed set',first,'mass',mass,'aggregate degree/gain, counts',dif,totals[0][dif],totals[1][dif],flush=True);return True
    print('live comparisons; common-row grade / aggregate / legality differences',scanned,changes,'first legality witness',example);return False
if __name__=='__main__':
    for g in PARENTS:
        for same in [True,False]:
            for old in [True,False]:print('same degree',same,'only old labels',old,'collision',probe(g,old,same),flush=True)
