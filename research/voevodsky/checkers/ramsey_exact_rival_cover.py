"""Enumerate all degree-exact families; find blue-seven hitting certificates over the entire rival set. Reverify each sufficient list using a separate exact oracle. Also measure clique participation/peeling after incidence saturation (not part of the coverage-only verdict)."""
from ramsey_saturated_degree_oracle import *
from pathlib import Path
import subprocess,tempfile

def covers(vs,n):
    b=[bytearray((len(vs)+7)//8) for _ in range(n)]
    for i,v in enumerate(vs):
        while v:
            bit=v&-v;v-=bit;b[bit.bit_length()-1][i//8]|=1<<(i%8)
    return [int.from_bytes(x,'little') for x in b]

def run():
    T=D.parent;src=json.loads((T/'ramsey_degree_exact_families.json').read_text());out=[]
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'exact.exe';subprocess.run(['rustc','--edition=2021','-O',str(Path(__file__).with_suffix('.rs')),'-o',str(exe)],check=True)
        for c in src:
            if not c['completes']:continue
            data=prepare(c);rows,dem,st,M,target,groups=data;real=set(rows.index(s) for s in target);raw=subprocess.run([str(exe)],input='\n'.join(' '.join(map(str,v)) for v in [sorted(target),dem,rows,*groups]),capture_output=True,text=True,check=True);viol=[];bydist=Counter();seen=set();sample={};good=0
            for l in raw.stdout.splitlines():
                ids=tuple(sorted(json.loads(l)));assert ids not in seen;seen.add(ids);rr=[rows[j] for j in ids];assert all(sum(s>>i&1 for s in rr)==k for i,k in enumerate(dem));v=violation(M,rr);dist=len(set(ids)-real);bydist[dist]+=1
                if v:viol.append(v);sample.setdefault(dist,rr)
                else:assert set(ids)==real;good+=1
            assert good==1;vs=list(set(viol));ds=covers(vs,len(rows));U=(1<<len(vs))-1;rem=U;selected=[]
            while rem:
                j=max(range(len(rows)),key=lambda i:(ds[i]&rem).bit_count());assert ds[j]&rem;selected.append(j);rem&=~ds[j]
            for j in selected[::-1]:
                union=0
                for i in selected:
                    if i!=j:union|=ds[i]
                if union==U:selected.remove(j)
            assert all(any(v>>j&1 for j in selected) for v in viol);rr,nodes=solve(data,selected);assert not rr
            # Independent of exact budgets after saturation: does degree>=7 peeling now find only the eight?
            sat=[s for g in groups for s in g];rounds=[len(sat)]
            while True:
                active=[s for s in sat if sum(t!=s and not(M[s]&M[t]) for t in sat)>=7]
                if len(active)==len(sat):break
                sat=active;rounds.append(len(sat))
            row=dict(record=c['record'],stages=st,degree_exact_families=len(seen),by_changed_rows=bydist,distinct_violation_masks=len(vs),selected=[rows[i] for i in selected],independent_replay_nodes=nodes,peeling_after_saturation=rounds);print(row,flush=True);out.append(row)
    (T/'ramsey_exact_rival_cover.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
