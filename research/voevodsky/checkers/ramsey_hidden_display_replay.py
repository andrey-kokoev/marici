"""Replay the edge intervention and the conditional traps; test projection plus triangle clearance on a disjoint interval."""
from ramsey_three_row_order import *
from collections import defaultdict

def run():
    g,h=load(4116),load(4117);r=json.loads((T/'ramsey_ordered_display_hidden.json').read_text())['collision'];p=r['panel'];A,z=p['A'],p['z'];_,s,_,f,e=p['cols'];diff=[(i,j) for i,j in combinations(range(27),2) if ((g[i]^h[i])>>j)&1];assert diff==[(22,23)] and g[z]==h[z] and [x&g[z] for x in g]==[x&h[z] for x in h];out=dict(edge=diff,triangle_after_slide=[])
    for a in (g,h):
        b=a[:]
        for j in (f,e):b[A]^=1<<j;b[j]^=1<<A
        ws=bad(b,[i for i in range(27) if i!=z]);out['triangle_after_slide'].append([q for q in ws if len(q)==3]);
    assert out['triangle_after_slide']==[[[22,23,26]],[]];gs={};groups=defaultdict(list)
    with gzip.open(CAT/'r38_27.g6.gz','rt') as fh:
        for n,line in enumerate(islice(fh,8193,12289),8193):
            a=decode(line.strip());gs[n]=a
            for z,m in enumerate(a):
                if m.bit_count()==7:groups[z,m,tuple(x&m for x in a)].append(n)
    ct=Counter();wits={};
    for (z,N,display),ns in groups.items():
        for p in panels(gs[ns[0]]):
            if z!=p['z']:continue
            A=p['A'];_,s,_,f,e=p['cols'];seen={}
            for n in ns:
                a=gs[n];ct['panels']+=1
                if (a[A]&a[e])&~(1<<z):continue
                state=tuple(coreok(a,z,[(A,i)],[(A,e)]) for i in (f,s));ct[str(state)]+=1;seen.setdefault(state,n)
            for a,b in combinations(seen,2):
                if a[0]==b[0] and a[1]==b[1]:continue
                key='opposite_unique' if sum(a)==sum(b)==1 else 'blue_verdict'
                if key not in wits:
                    rr=[]
                    for state in (a,b):
                        n=seen[state];cert=[]
                        for i in (f,s):
                            q=gs[n][:];
                            for j in (i,e):q[A]^=1<<j;q[j]^=1<<A
                            ws=bad(q,[j for j in range(27) if j!=z]);assert all(len(w)==8 for w in ws);cert.append(ws[:1]);
                        rr.append(dict(record=n,legal=state,eights=cert))
                    wits[key]=dict(panel=p,cases=rr)
    out.update(fresh_counts=ct,collisions=wits,cut_replays={});
    for line in (T/'ramsey_joint_cut_census.txt').read_text().splitlines()[:2]:
        tag,*nums=line.split();n,z,A,B,D,f,s=map(int,nums);g=load(n);assert any((p['z'],p['A'],p['B'],p['D'],p['cols'][3],p['cols'][1])==(z,A,B,D,f,s) for p in panels(g));tests={}
        for name,edges in [('first',[(A,f)]),('second',[(A,s)]),('other',[(B,s)]),('named',[(A,f),(A,s)]),('control',[(A,f),(B,s)])]:
            q=g[:];
            for i,j in edges:q[i]^=1<<j;q[j]^=1<<i
            ws=bad(q,[j for j in range(27) if j!=z]);tests[name]=dict(n=len(ws),example=ws[:1]);assert bool(ws)==(tag=='trap' and name=='named')
        out['cut_replays'][tag]=dict(record=n,tests=tests)
    (T/'ramsey_hidden_display_replay.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':run()
