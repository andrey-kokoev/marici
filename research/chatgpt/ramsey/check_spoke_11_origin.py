"""Track when the 11 misses become necessary without reserving a template.
Enumerate candidate Z on 28 and project pair and joint tests to Z."""
from check_spoke_partner_languages import g,F,L,X,Y,I,lang,resp,side,trip,star,blocked,FULL
from collections import Counter
M=F-g[11];X0=[x for x in X if 12 not in x];pool=lambda rows:sum(1<<I[z] for z in rows);reserve=pool([z for z in L if not z&M]);
def describe(name,w):
    G=[z for z in L if w>>I[z]&1];print(name,len(G),'outside',len([z for z in G if z&M]),'compulsory footprint misses',sorted(F-set.union(*map(set,G))) if G else '-')
W=[0]*5;outs=Counter();common=FULL
for x in X0:
    one=lang(x);W[0]|=one
    for y in Y:
        two=one&lang(y);W[1]|=two
        for b in (False,True):
            if blocked[x,b]>>I[y]&1:continue
            W[2]|=two
            for a in (False,True):
                for c in (False,True):
                    w=FULL^(blocked[x,a]|blocked[y,c]);
                    if a==b==c:
                        W[3]|=w;outs[b,a,c]+= (w&~reserve).bit_count()
                    else:W[4]|=w;outs[b,a,c]+=(w&~reserve).bit_count()
for n,w in zip(('X only','X and Y separately','legal XY','monochrome triangle','mixed triangle'),W):describe(n,w)
print('outside-reserve counts per mutual pattern',outs)
actual=0
for R in resp.values():
    for x in X0:actual|=R.get(x,0)
describe('actual 31',actual);print('other projections',[ (sorted(F-z), sorted(z&set(range(24,28)))) for z in L if ((W[2]&~reserve)>>I[z])&1]);assert W[4]==actual
B=set();C=Counter()
for x in X0:
    for y in Y:
        if blocked[x,False]>>I[y]&1:continue
        w=FULL&~(blocked[x,False]|blocked[y,False]|reserve)
        for z in L:
            if not (w>>I[z]&1):continue
            e=tuple((i,j) for i in range(28) for j in range(i+1,28) if j not in g[i] and not {i,j}&(x|y|z));C[e]+=1
print('common-second pair certificates',C);assert C=={((26,27),):816}
print('batch contacts among pair survivors',Counter((not bool(z&M),tuple(sorted(z&set(range(24,28))))) for z in L if W[2]>>I[z]&1));print('old columns matching forced F pattern',[u for u in range(28) if F-g[u]==M]);assert W[2]&reserve==actual
