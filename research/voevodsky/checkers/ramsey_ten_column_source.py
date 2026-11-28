"""Frozen 64-parent chart. No endpoint inputs to proposal selection."""
from ramsey_least_edit_fold import *
from itertools import product
from collections import defaultdict
import sys
T=D.parent;P=T/'ramsey_ten_column_proposals.json';Q=T/'ramsey_ten_column_scores.json'
def chart(g):
    z=next(i for i,s in enumerate(g) if s.bit_count()==7);N=[i for i in range(27) if g[z]>>i&1];C=N+[i for i in range(27) if i not in [z,*N]][:3];E=[i for i in range(27) if i not in [z,*C]];return z,C,E
def lit(r):return len(r)==3 and all(v-u>1 for u,v in zip(sorted(r),sorted(r)[1:]))
def coreok(g,z,rm,add):
    h=g[:];
    for i,j in rm+add:h[i]^=1<<j;h[j]^=1<<i
    return check(induced(h,[i for i in range(27) if i!=z]),(1<<26)-1,3,8)
def gen():
    out={};counts=Counter()
    with gzip.open(CAT/'r38_27.g6.gz','rt') as f:
        for n,l in enumerate(islice(f,1,65),1):
            g=decode(l.strip());z,C,E=chart(g);S={i:{j for j,x in enumerate(C) if g[i]>>x&1} for i in E};R=[i for i in E if lit(S[i])];counts['parents']+=1;counts['literal_rows']+=len(R)
            if n==1:out['block']=dict(record=n,root=z,columns=C,pair=[i for i in E if g[i].bit_count()==7][:2],seven=[C[k] for k in range(10) if k not in [0,2,4]])
            if 'fold' not in out:
                groups=defaultdict(dict)
                for u,v in combinations(R,2):
                    if g[u].bit_count()!=7 or g[v].bit_count()!=7 or g[u]>>v&1:continue
                    rm=[(v,j) for j in range(27) if (g[v]&~g[u])>>j&1];
                    if coreok(g,u,rm,[]):groups[(g[u]&g[v]).bit_count()].setdefault(int(bool(S[u]&S[v])),dict(z=u,rm=rm,add=[],pair=[u,v]));counts['legal_folds']+=1
                for grp in groups.values():
                    if len(grp)==2:out['fold']=dict(record=n,root=z,columns=C,arms=grp);break
            if 'slide' not in out:
                for i in R:
                    s=S[i];opts=[];grp={}
                    for j,d in product(sorted(s),[-1,1]):
                        k=j+d
                        if 0<=k<10 and k not in s and lit(s-{j}|{k}) and coreok(g,z,[(i,C[j])],[(i,C[k])]):opts.append((j,k))
                    for (j,k),(x,y) in combinations(opts,2):
                        if len({j,k,x,y})!=4:continue
                        rm=[(i,C[j]),(i,C[x])];ad=[(i,C[k]),(i,C[y])];t=s-{j,x}|{k,y}
                        if coreok(g,z,rm,ad):grp.setdefault(int(lit(t)),dict(z=z,rm=rm,add=ad,site=i));counts['legal_joint_pairs']+=1
                    if len(grp)==2:out['slide']=dict(record=n,columns=C,arms=grp);break
    out['counts']=counts;P.write_text(json.dumps(out,indent=1)+'\n');print(out)
def score():
    proposals=json.loads(P.read_text());out={}
    def read(n):
        with gzip.open(CAT/'r38_27.g6.gz','rt') as f:return decode(next(islice(f,n,None)).strip())
    r=proposals['block'];g=read(r['record']);u,v=r['pair'];s=r['seven'];out['block']=dict(red_internal=[(i,j) for i,j in combinations(s,2) if g[i]>>j&1],contacts=[[j for j in s if g[i]>>j&1] for i in (u,v)])
    for name in ['fold','slide']:
        if name not in proposals:continue
        r=proposals[name];g=read(r['record']);exact=search(g,sum(map(int.bit_count,g))//2-7-76+4);out[name]={}
        for key,a in r['arms'].items():
            hits=[w for w in exact['legal_outputs'] if w['delete']==a['z'] and all(tuple(sorted(e)) in w['remove'] for e in a['rm']) and all(tuple(sorted(e)) in w['add'] for e in a['add'])];out[name][key]=hits
    Q.write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':(gen if sys.argv[1]=='select' else score)()
