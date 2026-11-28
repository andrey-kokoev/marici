"""Independent exact maximum compatible family sizes on the four negative controls; no eighth-row assumption in the clique search after saturation."""
from ramsey_row_cut_tests import D,json,sets

def run():
    T=D.parent;out=[]
    for r in json.loads((T/'ramsey_saturated_port_gap.json').read_text())['runs']:
        for idx,(z,g) in enumerate(zip(r['deleted_sites'],r['cores'])):
            demands=sets(g,7);rows=demands[:];stages=[len(rows)]
            for d in sorted({8-v.bit_count() for v in g},reverse=True):
                q=sum(1<<j for j,v in enumerate(g) if 8-v.bit_count()==d);need=q.bit_count()*d;mx=max(((s&q).bit_count() for s in rows),default=0)
                if 8*mx<need:rows=[]
                if 8*mx==need:rows=[s for s in rows if (s&q).bit_count()==mx]
                stages.append(len(rows))
            miss=[sum(1<<j for j,q in enumerate(demands) if not s&q) for s in rows];adj=[sum(1<<j for j in range(i+1,len(rows)) if not m&miss[j]) for i,m in enumerate(miss)]
            def find(m,k):
                if not k:return []
                while m.bit_count()>=k:
                    b=m&-m;m-=b;i=b.bit_length()-1;w=find(m&adj[i],k-1)
                    if w is not None:return [rows[i]]+w
            F=(1<<len(rows))-1;assert find(F,7) is None
            for k in range(6,-1,-1):
                w=find(F,k)
                if w is not None:break
            out.append(dict(record=r['record'],dead_index=idx,z=z,stage_counts=stages,maximum=k,witness=w));print(out[-1]);
    (T/'ramsey_saturated_dead_gap.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
