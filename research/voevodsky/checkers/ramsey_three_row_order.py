"""Use only incidence with marked rows, not column order by vertex ID. Labels order test panels only. select before score."""
from ramsey_ten_column_source import *
from itertools import permutations
FP=T/'ramsey_three_row_order_proposals.json';FQ=T/'ramsey_three_row_order_scores.json'
def load(n):
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:return decode(next(islice(f,n,None)).strip())
def sites(mask):return [i for i in range(27) if mask>>i&1]
def panels(g):
    for z in range(27):
        N=g[z];rows=[(i,m&N) for i,m in enumerate(g) if (m&N).bit_count()==3];
        if N.bit_count()!=7:continue
        for A,a in rows:
            for B,b in rows:
                if (a&b).bit_count()!=2:continue
                for D,d in rows:
                    if (a&d).bit_count()!=1 or (b&d).bit_count()!=2 or (a&b&d).bit_count()!=1:continue
                    masks=[a&b&d,a&b&~d,d&~(a|b),a&~(b|d),b&d&~a];
                    if not all(m.bit_count()==1 for m in masks):continue
                    yield dict(z=z,A=A,B=B,D=D,cols=[m.bit_length()-1 for m in masks])
def select():
    o={};ct=Counter()
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:
        for n,line in enumerate(islice(f,1,4097),1):
            g=decode(line.strip());ct['parents']+=1
            for p in panels(g):
                ct['panels']+=1;p['record']=n;o.setdefault('order_block',p);z=p['z'];A=p['A'];_,c3,_,c5,c6=p['cols'];
                # Both alternatives add the same edge. A common red neighbor of A,6 would need to be removed in BOTH trials, but their cuts are distinct.
                if g[A]&g[c6]&~(1<<z):continue
                ct['both_triangle_safe']+=1
                if all(coreok(g,z,[(A,c)],[(A,c6)]) for c in (c5,c3)):o['retain']=p;break
            if 'retain' in o:break
    o['counts']=ct;FP.write_text(json.dumps(o,indent=1)+'\n');print(o)
def bad(g,vs):
    h=induced(g,vs);out=[]
    def rec(t,p,k,red):
        if not k:out.append([vs[i] for i in t]);return
        while p.bit_count()>=k:
            b=p&-p;p-=b;i=b.bit_length()-1;rec(t+[i],p&(h[i] if red else ~h[i]),k-1,red)
    for k in (3,8):rec([],(1<<len(vs))-1,k,k==3)
    return out

def score():
    o=json.loads(FP.read_text());p=o['order_block'];g=load(p['record']);z,A,B=p['z'],p['A'],p['B'];_,c3,c4,c5,c6=p['cols'];vs=[j for j in range(27) if j!=z];out={};order={}
    for name,ed in [('named',[(c5,c6)]),('reverse',[(c3,c4)]),('final',[(c5,c6),(c3,c4)])]:
        h=g[:];
        for c,d in ed:
            for j in [c,d]:h[A]^=1<<j;h[j]^=1<<A
        w=bad(h,vs);order[name]=dict(legal=not w,first=w[:1]);assert (not w)==coreok(g,z,[(A,c) for c,d in ed],[(A,d) for c,d in ed]);
    out['order']=order;h=g[:];
    for j in sites(g[B]&~(g[A]|1<<A)):h[B]^=1<<j;h[j]^=1<<B
    w=bad(h,[j for j in range(27) if j!=A]);assert all(len(q)==8 and B in q for q in w);out['block']=dict(eights=w,contain5=sum(c5 in q for q in w),contain6=sum(c6 in q for q in w));
    if 'retain' in o:
        p=o['retain'];g=load(p['record']);_,c3,_,c5,c6=p['cols'];A,z=p['A'],p['z'];ex=search(g,sum(map(int.bit_count,g))//2-7-76+4);arms={}
        for c,keep in [(c5,c3),(c3,c5)]:
            match=lambda s:s['delete']==z and tuple(sorted((A,c))) in s['remove'] and tuple(sorted((A,keep))) not in s['remove'] and tuple(sorted((A,c6))) in s['add'];arms[str(c)]={k:sum(match(s) for s in ex[k]) for k in ('eligible','legal_outputs')}
        out['retain']=arms
    FQ.write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':(select if sys.argv[1]=='select' else score)()
