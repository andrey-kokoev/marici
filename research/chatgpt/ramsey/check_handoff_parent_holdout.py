"""Freeze the cover-tag handoff, change one parent link after the marked
eight, then reselect and rewrite, with no requested result. Preserve BOTH
old seed layers internally. Report rejection gates separately from handoff."""
from check_55_cover_tag_handoff import parent,select,write_chart,handoff,K
from collections import Counter

def run(via):
    src=parent(via);n=len(src);stats=Counter();seen=set();examples={}
    for i,j in K(range(n),2):
        if j<8:continue
        g=[r.copy() for r in src];b=j not in g[i];common=(g[i]&g[j] if b else set(range(n))-{i,j}-g[i]-g[j]);k=2 if b else 3
        if any(all((v in g[u])==b for u,v in K(q,2)) for q in K(common,k)):continue
        g[i]^={j};g[j]^={i};stats['legal']+=1
        try:c=select(g)
        except (AssertionError,ValueError):continue
        stats['unique chart']+=1
        try:_,m,_=write_chart(g,c)
        except (AssertionError,ValueError):continue
        N=1+max(j for _,j in m);stats['written',N]+=1
        try:H,k,extra=handoff(m,c);key=('passed',N,k>0);stats[key]+=1;examples.setdefault(key,((i,j),len(H),k,list(map(sorted,extra))))
        except AssertionError as e:key=('handoff failed',N);stats[key]+=1;examples.setdefault(key,((i,j),str(e)))
    print(via,stats,examples,flush=True)
if __name__=='__main__':
    for via in ((3,5),(4,4)):run(via)
