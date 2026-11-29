"""Independent replay of marked counterexamples; both C1 arms have identical endpoint, cut count, and completion budget."""
from ramsey_three_row_order import *
import re

def run():
    scan=(T/'ramsey_three_row_order_scan.txt').read_text().splitlines();out={}
    for tag in ['retain','mirror']:
        n,z,A,B,D,*cols=map(int,re.findall(r'\d+',next(s for s in scan if s.startswith(tag+' '))));g=load(n);assert dict(z=z,A=A,B=B,D=D,cols=cols) in panels(g);c1,c3,c4,c5,c6=cols;res=dict(record=n,z=z,A=A,B=B,D=D,cols=cols)
        if tag=='retain':
            cap=sum(map(int.bit_count,g))//2-7-76+4;arms=[];ex=search(g,cap);res.update(cap=cap,total_eligible=len(ex['eligible']),total_legal=len(ex['legal_outputs']))
            for cut,keep in [(c5,c3),(c3,c5)]:
                h=g[:];
                for j in (cut,c6):h[A]^=1<<j;h[j]^=1<<A
                assert not bad(h,[j for j in range(27) if j!=z]);edge=lambda j:tuple(sorted((A,j)));matches=lambda s:s['delete']==z and edge(cut) in s['remove'] and edge(keep) not in s['remove'] and edge(c6) in s['add'];arms.append(dict(cut=edge(cut),keep=edge(keep),add=edge(c6),eligible=[s for s in ex['eligible'] if matches(s)],completes=[s for s in ex['legal_outputs'] if matches(s)]));
            res['arms']=arms
        else:
            h=g[:];
            for j in sites(g[B]&~(g[A]|1<<A)):h[B]^=1<<j;h[j]^=1<<B
            w=bad(h,[j for j in range(27) if j!=A]);assert w and all(len(s)==8 and B in s and c6 in s for s in w) and any(c5 not in s for s in w);res['eights']=w
        out[tag]=res
    (T/'ramsey_three_row_order_replay.json').write_text(json.dumps(out,indent=1)+'\n');print('retain',[(len(a['eligible']),len(a['completes'])) for a in out['retain']['arms']],'mirror',len(w),next(s for s in w if c5 not in s))
if __name__=='__main__':run()
