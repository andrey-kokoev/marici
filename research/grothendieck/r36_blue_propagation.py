"""Test triangle propagation and five-neighbor saturation before scoring against all attachments."""
from r36_red_certificates import graphs,certificates,Counter,combinations,predict,reduce
from operator import or_
from collections import defaultdict
stats=Counter();patterns=Counter();examples={}
for idx,g in enumerate(graphs()):
 for v in range(17):
    V=[j for j in range(17) if j!=v];a=[sum((g[j]>>k&1)<<z for z,k in enumerate(V)) for j in V];reds=certificates(a);bytriangle=reduce(or_,(a[i] for i in reds),0);bysat=sum(1<<i for i,N in enumerate(a) if N.bit_count()>=5);L=predict(a)[0];expected=65535^reduce(or_,L);assert not ((bytriangle|bysat)&~expected);res=expected&~bytriangle;miss=res&~bysat
    for name,bits in [('triangle',bytriangle),('sat only',res&bysat),('both',bytriangle&bysat),('miss',miss)]:stats[name]+=bits.bit_count()
    stats['all triangle cases']+=not res;patterns[res.bit_count(),miss.bit_count()]+=1
    R=sum(1<<i for i in reds);stats['certified reds themselves legal']+=R in L
    if res:
        i=(res&-res).bit_length()-1;examples.setdefault('res',(idx,v,V[i],[V[t] for t in reds],[V[t] for t in range(16) if a[i]>>t&1]))
print(stats,patterns,examples)
