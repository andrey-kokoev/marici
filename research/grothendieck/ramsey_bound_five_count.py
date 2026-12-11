"""Aggregate independent exterior scans, then compare with stored counts. See note for replay."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import csv,gzip,json,sys
from ramsey_first_nonzero_boundary import canonical,labels
from ramsey_gain_antichain import independent


def decode(s):
    n=ord(s[0])-63;g=[0]*n;assert len(s)==1+(n*(n-1)//2+5)//6
    for j in range(n):
        for i in range(j):
            k=j*(j-1)//2+i
            if (ord(s[1+k//6])-63)>>(5-k%6)&1:g[i]|=1<<j;g[j]|=1<<i
    return tuple(g)

def literal(g):
    # Independent audit: count pairs using the five-set's induced degrees.
    from ramsey_first_nonzero_boundary import induced
    return sum(all(x.bit_count()==2 for x in induced(g,T)) for T in combinations(range(len(g)),5))

def main(folder,export=False):
    root=Path(__file__).parent;report={};final_shapes=set()
    for n in (15,16,17):
        hist=Counter();exterior=0;seen=set();example=None
        for line in (folder/f'ramsey-bound5-{n}.out').read_text().splitlines():
            b,h,*bucket=line.split();g=decode(b);w=decode(h);weight=labels(g);assert b not in seen;seen.add(b)
            assert len(g)==n-5 and len(w)==n and tuple(s&((1<<len(g))-1) for s in w[:len(g)])==g
            assert all(not(w[i]&w[j]) for i,j in combinations(range(n),2) if w[i]>>j&1)
            assert max(map(int.bit_count,independent(w)))==5
            qs={int(q):int(z) for t in bucket for q,z in [t.split(':')]};exterior+=1
            if example is None:example=h;assert literal(w) in qs
            for q,z in qs.items():hist[q]+=weight*z
            if n==17:final_shapes.add(canonical(w))
        total=comb(n,5)*12*sum(Fraction(z,q) for q,z in hist.items());assert total.denominator==1 and total>0
        report[str(n)]={'productive_exterior_shapes':exterior,'labeled_fillings':int(total),'marked_counts_fixed_pentagon':dict(sorted(hist.items())),'example_graph6':example}
        print(n,'productive exteriors',exterior,'total',int(total),'pentagons range',min(hist),max(hist),flush=True)
    # If the recovered witnesses account for the whole mass, they give a complete generation seed at 17.
    mass=sum(map(labels,final_shapes));print('17 witness class count/mass',len(final_shapes),mass,flush=True)
    assert mass==report['17']['labeled_fillings']
    for g in final_shapes:
        I=independent(g);M=[s for s in I if s.bit_count()==5];assert not any(all(s&t for t in M) for s in I)
    report['18']={'labeled_fillings':0,'order17_inextensible_shapes':len(final_shapes)}
    # Read catalogue totals only after the independent calculation and terminality test.
    flow={int(row[0]):int(row[2]) for row in list(csv.reader((root/'ramsey_core_flow.csv').open()))[1:] if row[1]=='5'}
    for n in (15,16,17):assert report[str(n)]['labeled_fillings']==flow[n]
    # Separate per-multiplicity comparison using the destination catalogues.
    base=root.parent/'chatgpt'/'ramsey'
    with gzip.open(base/'r36_16.g6.gz','rt') as f:lines16=f.read().splitlines()
    for n,lines in [(16,lines16),(17,(base/'pauli-realization-catalogues'/'r36_17.g6').read_text().splitlines())]:
        ref=Counter()
        for line in lines:
            g=decode(line);two=[[(x&y).bit_count() for y in g] for x in g];s=sum(sum(a*b for a,b in zip(two[i],two[j])) for i,j in combinations(range(n),2) if g[i]>>j&1);q,r=divmod(s,5);assert not r
            if n==17:assert q==literal(g) and canonical(g) in final_shapes
            ref[q]+=labels(g)
        assert {q:q*z for q,z in ref.items()}=={q:comb(n,5)*12*z for q,z in report[str(n)]['marked_counts_fixed_pentagon'].items()};print(n,'per-q comparison passed on',len(lines),'catalogue shapes')
    dest=root/'ramsey_bound_five_counts.json';report=json.loads(json.dumps(report))
    if export:dest.write_text(json.dumps(report,indent=2)+'\n')
    else:assert report==json.loads(dest.read_text())

if __name__=='__main__':main(Path(sys.argv[1]),'--export' in sys.argv)
