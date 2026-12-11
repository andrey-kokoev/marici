"""Usage: python ramsey_final_cover_check.py /path/to/compiled/automaton"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from subprocess import check_output
import json,sys
from ramsey_reachable_word_basis import code,delete,aut,grade,order_counts_cached
from ramsey_gain_antichain import independent


def run(exe):
    root=Path(__file__).parent;db=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());tables=json.loads((root/'ramsey_strip_egf.json').read_text());G={8:list(map(tuple,db['parent_adjacency'])),9:list(map(tuple,db['child_adjacency']))};G[7]=sorted({code(delete(g,i)) for g in G[8] for i in range(8)})
    from math import comb
    for n in (7,8,9):
        k=4;s=n-k;emit=n==7
        data=check_output([exe,str(n),str(k)]+(['--graphs'] if emit else []),text=True).splitlines();counts={};seen=set();bygraph=Counter()
        for line in data:
            if not line.startswith('G '):
                u,z=line.split();counts[u]=int(z);continue
            _,u,z=line.split();z=int(z);assert z not in seen;seen.add(z)
            h=[];last=0;w=''
            for j in range(n):
                row=(z>>(j*(j-1)//2))&((1<<j)-1);assert not any(row>>i&1 and row&h[i] for i in range(j))
                h=[b|((row>>i&1)<<j) for i,b in enumerate(h)]+[row];a=max(map(int.bit_count,independent(h)));w+='I' if a>last else 'S';last=a
            assert w==u;bygraph[w]+=1
        ref=Counter()
        for g in G[n]:
            if n-grade(g)!=k:continue
            for u,z in order_counts_cached(g).items():assert z%aut(g)==0;ref[u]+=z//aut(g)
        assert counts==ref and (not emit or bygraph==ref)
        def value(tag):
            total=0
            for bp,w in tables[str(k)][tag].items():
                b,p=map(int,bp.split(','));total+=Fraction(w)*comb(s,p)*b**(s-p) if p<=s else 0
            return comb(n,k)*total
        total=sum(counts.values());stay=sum(z for u,z in counts.items() if u.endswith('S'));assert (total,n*stay)==(value('total'),value('stay_times_n'));print(n,len(counts),total,stay,len(seen),flush=True)

if __name__=='__main__':run(sys.argv[1])
