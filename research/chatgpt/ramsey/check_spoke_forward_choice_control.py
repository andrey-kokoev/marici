"""Test whether losing at the cheap switched companion implies a branch
bound. Hold X fixed and free both later rows, including all mutual links.
Find the minimum next-row cost for reaching 31; no budget on row 31."""
from check_spoke_five_release_records import run,enum
from check_minimum_release_batches import problem
from pysat.card import CardEnc,EncType
from collections import Counter

def audit():
    g=run((3,5),False);V=set(range(28));F=set.intersection(*g[24:]);X=enum(g,F,6,[]);s,v=problem(g,3);top=max(v.values());budget={};res={};witness={}
    with s:
        for k in range(6,len(F)+1):
            top+=1;flag=top;code=CardEnc.atmost([-v[i,29] for i in F],k,top_id=top,encoding=EncType.seqcounter);top=max(top,code.nv);budget[k]=flag;s.append_formula([[-flag,*c] for c in code.clauses])
        for x in X:
            a=[v[i,28]*(1 if i in x else -1) for i in V];cheap=s.solve(assumptions=a+[budget[7],v[25,29]])
            for k in budget:
                if s.solve(assumptions=a+[budget[k]]):
                    m=set(s.get_model());witness[x]=(sorted(i for i in V if v[i,29] in m),sorted(i for i in V if v[i,30] in m),[int(v[i,j] in m) for i,j in [(28,29),(28,30),(29,30)]]);break
            else:k=None
            res[x]=(cheap,k)
    print('switched cheap vs unrestricted minimum next cost',Counter(res.values()),flush=True)
    for x,(cheap,k) in res.items():
        if not cheap and k is not None:
            others=[z for z in X if res[z][0] and z&F==x&F];z=min(others,key=lambda t:len(t^x)) if others else None
            print('rescued X',sorted(x),'cost',k,'witness',witness[x],'nearest cheap sibling',sorted(x^z) if z else None);break
    return g,F,res,witness
if __name__=='__main__':audit()
