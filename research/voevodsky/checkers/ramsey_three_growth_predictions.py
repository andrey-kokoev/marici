"""Frozen three-way falsification. Oracle: admitted four-site extensions. Scores never see those extensions."""
from collections import defaultdict,Counter
from itertools import combinations
from ramsey_marked_port_prior import run,T,json,model
from ramsey_slide_hidden_link_queries import CAT,decode
from ramsey_retention_slice import check

def measure(n,prior,controls=False,**path_args):
    data={};ext=defaultdict(dict)
    def collect(p,F,ctx,label):
        if len(ctx) not in (3,4):return
        k=tuple(ctx);z=sum(1<<j for j in prior if label(j))
        if len(ctx)==3:data[k]=z
        else:
            for i,(x,m) in enumerate(k):
                dest=ext[k[:i]+k[i+1:]];dest[x]=dest.get(x,0)|z
    base=run(n,selection=collect,**path_args);p=base['path'];g=decode((CAT/'r37_22.g6').read_text().splitlines()[base['record']]);P=set(p);ports=list(range(22,26));V=set(range(22))-P;ids=lambda xs:sum(1<<x for x in xs);core=ids(p+ports);prior=list(prior)
    def rows(col,j):return [ids(p[i-1] for i in (a,b,7 if t==j else 8)) for t,(a,b) in enumerate([(1,5),(2,5),(1,col),(2,col)])]
    def single(x,m,rs):
        h=[0]*26;old=ids(p+[x]);
        for v in p+[x]:h[v]=g[v]&old
        for j,r in enumerate(rs):
            h[22+j]=r|(1<<x if m>>j&1 else 0)
            for v in p+[x]:
                if h[22+j]>>v&1:h[v]|=1<<(22+j)
        return check(h,core|1<<x,3,7)
    c1={};c3={}
    for x in V:
        adm=[m for m in range(16) if all(single(x,m,rows(c,None)) for c in (4,6))];c1[x]=[sum(bool(g[x]>>p[6]&1 and m>>j&1) for m in adm) for j in range(4)];c3[x]=[any(single(x,m,rows(4,j)) for m in adm) for j in range(4)]
    ct=Counter();ex={}
    def compare(tag,a,b,mask,details):
        A=bool(mask>>a&1);B=bool(mask>>b&1);ct[tag+'_baseline_success']+=A;ct[tag+'_success']+=B;ct[tag+'_changed']+=a!=b
        key=tag+('_gain' if B else '_loss');
        if A!=B:
            ct[key]+=1
            if key not in ex:ex[key]=dict(**details,baseline_port=22+a,chosen_port=22+b,successful_ports=[22+j for j in prior if mask>>j&1])
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1];
        if len(rivals)<2:continue
        ct['contexts']+=1;rset={x for x,m in ctx};unused=V-rset;capacity={j:sum(c3[x][j] for x in unused) for j in rivals};j3=max(rivals,key=capacity.get);ct['c3_top_tie']+=sum(z==capacity[j3] for z in capacity.values())>1;anysite=0;sixes={};fives={}
        for x,ok in ext.get(ctx,{}).items():
            ct['offers']+=1;anysite|=ok;best=min(c1[x][j] for j in rivals);leaders=[j for j in rivals if c1[x][j]==best];a=leaders[0];detail=dict(contacts=ctx,site=x,c1_scores=c1[x],legal_ports=[22+j for j in rivals]);compare('c1',rivals[0],a,ok,detail)
            if len(leaders)==1:continue
            ct['c1_top_tie']+=1;ct['c2_hidden_pair_reads_cold']+=6;score={};short={}
            for j in leaders:
                if j not in sixes:
                    red=rows(4,j)[j]|ids(v for v,m in ctx if m>>j&1);pool=[v for v in P|rset if v!=p[7] and not (red|g[p[7]])>>v&1];sixes[j]=[ids(q)|1<<p[7] for q in combinations(pool,4) if all(not g[u]>>v&1 for u,v in combinations(q,2))]
                    if controls:fives[j]=[ids(q)|1<<p[7] for q in combinations(pool,3) if all(not g[u]>>v&1 for u,v in combinations(q,2))]
                score[j]=sum(not (q&g[x]) for q in sixes[j])
                if controls:short[j]=sum(not(q&g[x]) for q in fives[j])
            b=min(leaders,key=score.get);ct['c2_top_tie']+=sum(z==score[b] for z in score.values())>1;compare('c2',a,b,ok,dict(**detail,c2_scores=score))
            if controls:
                for tag,s in [('vs_five',short),('vs_binary',{j:bool(score[j]) for j in leaders})]:
                    rival=min(leaders,key=s.get);ct[tag+'_top_tie']+=sum(val==s[rival] for val in s.values())>1
                    compare(tag,rival,b,ok,dict(**detail,sixes=score,control=s))
        compare('c3',rivals[0],j3,anysite,dict(contacts=ctx,capacity=capacity));ct['growable']+=bool(anysite)
    row=dict(record=base['record'],path=p,counts=ct,examples=ex);print(row['record'],ct,flush=True);return row
if __name__=='__main__':
    import sys
    controls='--equal-read' in sys.argv;n=118 if controls else 115;prior=json.loads(model.read_text())['veto']['order'];out=[]
    for _ in range(3):
        r=measure(n,prior,controls);out.append(r);n=r['record']+1
    (T/('ramsey_growth_equal_read_control.json' if controls else 'ramsey_three_growth_predictions.json')).write_text(json.dumps(out,indent=2)+'\n')
