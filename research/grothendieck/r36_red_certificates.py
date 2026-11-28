"""Choose exclusion witnesses before consulting the full legal attachment decoder."""
from r36_blind_attachment import graphs,predict,Counter,reduce,and_
from itertools import combinations

def certificates(a):
 ind=[]
 def visit(p,s):
    ind.append(s)
    while p:
        b=p&-p;p^=b;visit(p&~a[b.bit_length()-1],s|b)
 visit(65535,0);F=sorted(s for s in ind if s.bit_count()==5);out={}
 for i in range(16):
    b=1<<i;M=[s for s in ind if not s&b and all((b|s)>>j&1 or a[j]&s for j in range(16))];U=(1<<len(M))-1;cov=[sum(1<<k for k,s in enumerate(M) if not q&s) for q in F];rem=U;G=[]
    while rem:
        j=max(range(len(F)),key=lambda j:(cov[j]&rem).bit_count());
        if not cov[j]&rem:break
        rem &= ~cov[j];G.append(F[j])
    if rem:continue
    # Three largest individual cover sizes bound the union; do not omit possible covers.
    C=sorted(set(cov),key=int.bit_count,reverse=True);short=False
    if sum(z.bit_count() for z in C[:3])>=U.bit_count():short=any((x|y|z)==U for x,y,z in combinations(C+[0,0],3))
    out[i]=(G,short)
 return out
if __name__=='__main__':
 hist=Counter();short=0;best=None
 for idx,g in enumerate(graphs()):
    for v in range(17):
        V=[j for j in range(17) if j!=v];a=[sum(((g[j]>>k)&1)<<u for u,k in enumerate(V)) for j in V];out=certificates(a);assert sum(1<<i for i in out)==reduce(and_,predict(a)[0]);
        for i,(G,s) in out.items():
            hist[len(G)]+=1;short+=s
            if best is None or len(G)<best[0]:best=len(G),idx,v,V[i],[[V[t] for t in range(16) if q>>t&1] for q in G]
 print('greedy histogram',sorted(hist.items()),'<=3 exact',short,'best',best)
