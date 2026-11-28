"""Source-only search for globally cheapest retained-link repair under the declared 26-core objective. A known route gives a cost cap but no coloring input."""
from ramsey_port_descendants import D,CAT,decode,gzip,islice,json,combinations,check,induced,Path,tempfile,subprocess
from collections import Counter

def search(a,cap):
    edges=sum(v.bit_count() for v in a)//2;stats=[];cs=set();outs=[];eligible=[]
    with tempfile.TemporaryDirectory() as td:
        def invoke(name,data):
            exe=Path(td)/(name+'.exe');subprocess.run(['rustc','--edition=2021','-O',str(Path(__file__).with_name(name+'.rs')),'-o',str(exe)],check=True);return subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
        for l in invoke('ramsey_unrestricted_minimum',' '.join(map(str,[cap,*a]))):
            k,z,s=l.split(' ',2);z=int(z);s=json.loads(s)
            if k=='core':cs.add((z,tuple(s)))
            else:assert k=='done' and z==len(stats);stats.append(s)
        assert len(stats)==27;cs=sorted(cs);data='\n'.join(' '.join(map(str,g)) for z,g in cs);done=[]
        for k,(z,g) in enumerate(cs):
            vs=[i for i in range(27) if i!=z];assert check(g,(1<<26)-1,3,8) and sum(map(int.bit_count,g))==152;adds=[];rm=[]
            for i,j in combinations(range(26),2):
                old=a[vs[i]]>>vs[j]&1;new=g[i]>>j&1
                if old!=new:(rm if old else adds).append((vs[i],vs[j]))
            assert len(adds)+len(rm)==edges-a[z].bit_count()-76+2*len(adds)<=cap;eligible.append(dict(delete=z,add=adds,remove=rm,cost=len(adds)+len(rm)))
        for l in invoke('ramsey_saturated_port_census',data):
            k,s=l.split(' ',1)
            if k=='done':done.append(int(s));continue
            i,v=s.split(' ',1);i=int(i);z,g=cs[i];rows=json.loads(v);b=list(g)+[r|1<<34 for r in rows]+[255<<26];
            for j,r in enumerate(rows,26):
                for t in range(26):b[t]|=(r>>t&1)<<j
            legal=check(b,(1<<35)-1,3,9);assert legal==(k=='legal');
            if legal:outs.append(dict(**eligible[i],rows=rows,core_labels=[j for j in range(27) if j!=z]))
        assert done==list(range(len(cs)))
    print('core count',len(cs),'trials',list(map(sum,zip(*stats))),'wins',[(r['cost'],r['delete'],r['add']) for r in outs],flush=True);return dict(source_edges=edges,cap=cap,by_number_of_additions=[sum(s[i] for s in stats) for i in range(3)],eligible=eligible,legal_outputs=outs,minimum=min((r['cost'] for r in outs),default=None))

def run():
    idx=374184
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:a=decode(next(islice(f,idx,None)).strip())
    result=search(a,14);outs=result['legal_outputs'];assert result['minimum']==14;u,v=2,5;hits={r['delete']:r for r in outs if r['delete'] in (u,v)};inter=a[u]&a[v];nn=lambda m:[i for i in range(27) if m>>i&1];common_rm=set(hits[u]['remove'])&set(hits[v]['remove']);assert set(hits[u]['add'])==set(hits[v]['add']);
    for i,j in [(u,v),(v,u)]:assert set(hits[i]['remove'])-common_rm=={tuple(sorted((j,k))) for k in nn(a[j]&~(a[i]|1<<i))};
    out=dict(record=idx,**result,fold=dict(vertices=[u,v],shared=nn(inter),common_cuts=sorted(common_rm)));(D.parent/'ramsey_least_edit_fold.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
