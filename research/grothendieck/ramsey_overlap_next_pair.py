"""Look for reachable singleton residual demands with different next-branch
counts. Any two singleton false demands agree under arbitrarily many rounds of
unmarked overlap refinement. Test by enumerating late-cut completions."""
from ramsey_global_overlap_fold import count
from ramsey_reachable_histogram_split import bits

def inspect(layer,P,unread,classes):
 free=unread&((1<<len(P))-1);suffix=list(bits(free))
 if len(suffix)!=2:return layer
 ids={hs[0]:(c,m) for (c,m),hs in classes.items()};found={}
 for st in layer:
    if st.bit_count()!=1:continue
    c,m=ids[st.bit_length()-1]
    if c!=0 or m.bit_count()!=1:continue
    p=suffix[0];tot=[0,0];x=free
    while True:
        if ~x&m:tot[(x>>p)&1]+=1
        if not x:break
        x=(x-1)&free
    found[P[m.bit_length()-1]]=tot
 print('unread',[P[i] for i in suffix],'singleton false demands -> [false branch,true branch]',found)
 assert sorted(map(sorted,found.values()))==[[0,2],[1,1]]
 return layer
if __name__=='__main__':print(count(8,3,7,inspect))
