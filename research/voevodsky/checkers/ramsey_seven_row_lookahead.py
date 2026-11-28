"""Control WITHOUT degree saturation. Enumerate all compatible seven-row families, collect every common partner (including earlier labels) and verify the eight extensions count with multiplicity."""
from ramsey_coverage_alone import D,json,model
from collections import Counter

def run():
    src=json.loads((D.parent/'ramsey_degree_exact_families.json').read_text());out=[]
    for c in src:
        if not c['completes']:continue
        rs,_,adj=model(c['core']);full=(1<<len(rs))-1;hist=Counter();active=0;outputs=set();example=None
        def rec(opts,common,p):
            nonlocal active,example
            if len(p)==7:
                hist[common.bit_count()]+=1;active|=sum(1<<j for j in p)
                if not common and example is None:example=[rs[j] for j in p]
                while common:
                    b=common&-common;common-=b;outputs.add(tuple(sorted([rs[j] for j in p]+[rs[b.bit_length()-1]])))
                return
            while opts.bit_count()>=7-len(p):
                b=opts&-opts;opts-=b;j=b.bit_length()-1;rec(opts&adj[j],common&adj[j],p+[j])
        rec(full,full,[]);assert sum(k*v for k,v in hist.items())==8*len(outputs);r=dict(record=c['record'],seven_family_extension_hist=hist,participating_rows_at_seven=active.bit_count(),eight_families=len(outputs),dead_seven_example=example);out.append(r);print(r)
    (D.parent/'ramsey_seven_row_lookahead.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
