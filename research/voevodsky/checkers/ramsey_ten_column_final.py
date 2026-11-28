"""Score the first positive arms, without treating them as matched contrasts."""
from ramsey_ten_column_source import *
import re

def run():
    proposal=(T/'ramsey_ten_column_sim_proposals.txt').read_text();fn,u,v=map(int,re.search(r'firstfold (\d+) (\d+) (\d+)',proposal).groups());sn,z,i,j,k,x,y=map(int,re.search(r'firstslide (\d+) (\d+) (\d+) \[(\d+), (\d+), (\d+), (\d+)\]',proposal).groups());assert 'slide ' not in proposal.replace('firstslide ','');ans={}
    for idx in (1,fn,sn):
        with gzip.open(CAT/'r38_27.g6.gz','rt') as f:g=decode(next(islice(f,idx,None)).strip());root,C,E=chart(g)
        if idx==1:
            p=json.loads(P.read_text())['block'];assert p['columns']==C;ab=p['pair'];blues=[];cert=[]
            for t in combinations(range(10),3):
                if not lit(set(t)):continue
                s=[C[j] for j in range(10) if j not in t];A,B=[{j for j in s if g[a]>>j&1} for a in ab];
                if all(not g[i]>>j&1 for i,j in combinations(s,2)):
                    blues.append(t)
                    if A and B and not A&B:cert.append(t)
            ans['block']=dict(record=idx,literal_rows=sum(lit(set(t)) for t in combinations(range(10),3)),independent_complements=blues,certificates=cert);continue
        name='fold' if idx==fn else 'slide';arms=[];srow=lambda i:{j for j in range(10) if g[i]>>C[j]&1};
        if name=='fold':
            assert lit(srow(u)) and lit(srow(v)) and srow(u)&srow(v);meta=dict(pair=[u,v],shared=[C[j] for j in sorted(srow(u)&srow(v))]);
            for z0,i0 in [(u,v),(v,u)]:arms.append((z0,[(i0,t) for t in range(27) if (g[i0]&~g[z0])>>t&1],[]))
        else:
            rm=[(i,C[j]),(i,C[x])];ad=[(i,C[k]),(i,C[y])];assert root==z and lit(srow(i)-{j,x}|{k,y});arms=[(z,rm,ad)];meta=dict(singly_legal=[coreok(g,z,[r],[a]) for r,a in zip(rm,ad)])
        assert all(coreok(g,zz,rm,ad) for zz,rm,ad in arms);cap=sum(map(int.bit_count,g))//2-7-76+4;exact=search(g,cap);results=[]
        for zz,rm,ad in arms:
            matches=lambda s:s.get('delete')==zz and all(tuple(sorted(e)) in s['remove'] for e in rm) and all(tuple(sorted(e)) in s['add'] for e in ad)
            candidates=[s for s in exact['eligible'] if matches(s)];res=dict(delete=zz,cut=rm,add=ad,eligible=len(candidates),wins=[s for s in exact['legal_outputs'] if matches(s)]);results.append(res)
            if candidates and name=='slide':
                assert len(candidates)==1;h=g[:];choice=candidates[0]
                for a,b in choice['remove']+choice['add']:h[a]^=1<<b;h[b]^=1<<a
                h=induced(h,[k for k in range(27) if k!=zz]);assert check(h,(1<<26)-1,3,8)
                import tempfile,subprocess
                with tempfile.TemporaryDirectory() as td:
                    exe=Path(td)/'free.exe';subprocess.run(['rustc','--edition=2021','-O',str(Path(__file__).with_name('ramsey_free_port_census.rs')),'-o',str(exe)],check=True);receipt=subprocess.run([str(exe)],input=' '.join(map(str,h)),text=True,capture_output=True,check=True).stdout.strip();assert receipt=='done 0'
                res.update(core=h,free_census=receipt);meta['single_triangle_middle']=[[k for k in range(27) if k!=zz and k!=b and (g[i]&g[c])>>k&1] for (_,b),(_,c) in zip(rm,ad)]
        ans[name]=dict(record=idx,cap=cap,results=results,**meta)
    print(ans);(T/'ramsey_ten_column_final.json').write_text(json.dumps(ans,indent=1)+'\n')
if __name__=='__main__':run()
