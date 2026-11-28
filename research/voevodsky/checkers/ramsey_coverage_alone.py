"""Exhaust all coverage eight-cliques and replay local peeling on the two completing labeled cores. No vertex budget or preselected rows in the search."""
from ramsey_row_cut_tests import D,json,sets
from collections import Counter

def model(g):
    rows=sets(g,7);miss=[sum(1<<j for j,q in enumerate(rows) if not s&q) for s in rows];adj=[sum(1<<j for j,v in enumerate(miss) if j!=i and not m&v) for i,m in enumerate(miss)];return rows,miss,adj

def run():
    T=D.parent;src=json.loads((T/'ramsey_degree_exact_families.json').read_text());out=[]
    for c in src:
        if not c['completes']:continue
        rows,miss,adj=model(c['core']);f=(1<<len(rows))-1;remain=f;sizes=[len(rows)]
        while True:
            new=sum(1<<i for i,a in enumerate(adj) if remain>>i&1 and (a&remain).bit_count()>=7)
            if new==remain:break
            remain=new;sizes.append(new.bit_count())
        samples=[];total=0;used=0;degrees=0
        def visit(m,p):
            nonlocal total,used,degrees
            if len(p)==8:
                total+=1;rr=[rows[i] for i in p];used|=sum(1<<i for i in p);ok=all(sum(s>>i&1 for s in rr)==8-v.bit_count() for i,v in enumerate(c['core']));degrees+=ok
                if len(samples)<3:samples.append(dict(rows=rr,degree_exact=ok))
                return
            while m.bit_count()>=8-len(p):
                b=m&-m;m-=b;i=b.bit_length()-1;visit(m&adj[i],p+[i])
        visit(remain,[]);assert degrees==1;stats=dict(record=c['record'],round_sizes=sizes,coverage_families=total,participating_rows=used.bit_count(),degree_exact=degrees,samples=samples);out.append(stats);print(stats,flush=True)
    (T/'ramsey_coverage_alone.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
