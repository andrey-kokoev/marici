"""Compare constructed families with direct full completions per labeled core. timing excludes core generation and compilation. Resume a long holdout run only between complete records."""
from ramsey_cuts_first import D,Path,json,subprocess,tempfile,sha256,perf_counter,median,bytes_in,read,check
import sys

def census(exe,data,n,kind):
    t=perf_counter();lines=subprocess.run([str(exe)]+(['gap'] if kind=='gap' else []),input=data,text=True,capture_output=True,check=True).stdout.splitlines();out=[];bad=[];done=[]
    for l in lines:
        tag,v=l.split(' ',1)
        if tag=='done':done.append(int(v));continue
        if kind=='free':i=int(tag)
        else:i,v=v.split(' ',1);i=int(i)
        (bad if tag=='spurious' else out).append((i,sorted(json.loads(v))))
    assert done==list(range(n));out.sort();bad.sort();return perf_counter()-t,out,bad

def verify(g,rows,k,full):
    assert len(set(rows))==k and all(s.bit_count()==7 and all(not s&g[j] for j in range(26) if s>>j&1) for s in rows);a=g[:]+[s|1<<(26+k) for s in rows]+[((1<<k)-1)<<26];
    for j,s in enumerate(rows,26):
        for i in range(26):a[i]|=(s>>i&1)<<j
    if full:return check(a,(1<<len(a))-1,3,9)
    for i,s in enumerate(rows):
        for q in rows[:i]:
            from ramsey_retention_slice import has
            assert not has([~v for v in g],((1<<26)-1)&~(s|q),7)
    return True

def run(mode):
    T=D.parent;audit=json.loads((T/'ramsey_cuts_first_audit.json').read_text())['runs'];allids={r['record'] for r in json.loads((T/'ramsey_double_cross_paths.json').read_text())['cases']};ids=sorted(allids-{r['record'] for r in audit}) if mode=='transfer' else [r['record'] for r in audit];here=Path(__file__);stems=['ramsey_saturated_port_census','ramsey_free_port_census','ramsey_cuts_first'];pins={p.name:sha256(p.read_bytes()).hexdigest() for p in [here,*[here.with_name(s+'.rs') for s in stems+['ramsey_six_hit_search']]]};p=T/f'ramsey_saturated_port_{mode}.json';out=json.loads(p.read_text()) if p.exists() else dict(pins=pins,runs=[]);assert out['pins']==pins
    with tempfile.TemporaryDirectory() as td:
        exes=[]
        for s in stems:
            exe=Path(td)/(s+'.exe');subprocess.run(['rustc','--edition=2021','-O',str(here.with_name(s+'.rs')),'-o',str(exe)],check=True);exes.append(exe)
        for idx in ids:
            if any(r['record']==idx for r in out['runs']):continue
            if mode=='transfer':
                b=read(idx);ls=subprocess.run([str(exes[2]),'cuts','quiet'],input=bytes_in([b]),text=True,capture_output=True,check=True).stdout.splitlines();cores=set();done=[]
                for l in ls:
                    k,z,v=l.split(' ',2)
                    if k=='done':done.append(int(z));continue
                    assert k=='core';cores.add((int(z),tuple(json.loads(v))))
                assert done==list(range(27));cores=sorted(cores);gs=[list(g) for _,g in cores];zs=[z for z,_ in cores]
            else:
                r=next(r for r in audit if r['record']==idx);eligible=[c for c in r['details'] if mode!='gap' or not c['completes']];gs=[c['core'] for c in eligible];zs=[c['z'] for c in eligible]
            assert gs and all(check(g,(1<<26)-1,3,8) for g in gs);data=bytes_in(gs);pack=dict(record=idx,cores=gs,deleted_sites=zs)
            if mode=='gap':
                _,w,_=census(exes[0],data,len(gs),'gap');assert all(verify(gs[i],rows,7,False) for i,rows in w);pack['seven_witnesses']=w;print(idx,'gap',len(w),'of',len(gs),flush=True)
            else:
                times=[];outputs={};bad=[]
                for trial in range(5 if mode=='timing' else 1):
                    pair={}
                    for arm in (('free','construct') if trial%2==0 else ('construct','free')):
                        tm,w,sp=census(exes[int(arm=='free')],data,len(gs),arm);pair[arm]=tm
                        if arm in outputs:assert outputs[arm]==w
                        outputs[arm]=w
                        if arm=='construct':bad=sp
                    times.append(pair)
                assert all(verify(gs[i],rs,8,True) for stream in outputs.values() for i,rs in stream);assert all(not verify(gs[i],rs,8,True) for i,rs in bad);pack.update(times=times,median_ratio=median(v['construct']/v['free'] for v in times),families=outputs,spurious=bad);print(idx,len(gs),len(outputs['free']),len(outputs['construct']),len(bad),pack['median_ratio'],flush=True)
            out['runs'].append(pack);tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(out,indent=1)+'\n');tmp.replace(p)
if __name__=='__main__':run(sys.argv[1])
