"""Fixed live-column rule on a new path. All clique decisions in the small two-site context are made with the hidden pair overwritten, not looked up. CNF compares whole legal parent completions."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json,firstpath
from itertools import product
from pathlib import Path
import sys,tempfile,subprocess
A=T/'ramsey_slide_live_column_contexts.json';R=T/'ramsey_slide_live_column_decisions.json'
def make(p,F,sites,masks,edge,c,post=False):
    vs=set(p)|set(sites);h={i:{j for j in vs if j in F[i] or i in F[j]} for i in vs};
    if edge and len(sites)==2:
        x,y=sites;h[x].add(y);h[y].add(x)
    for b,row in enumerate([(1,5,8),(2,5,8),(1,c,8),(2,c,7 if post else 8)]):
        j=22+b;h[j]={p[i-1] for i in row}|{x for x,m in zip(sites,masks) if m>>b&1};
        for i in h[j]:h[i].add(j)
    return h

def select():
    for n,line in enumerate((CAT/'r37_22.g6').read_text().splitlines()[1:],1):
        g=decode(line);p=firstpath({i:{j for j in range(22) if v>>j&1} for i,v in enumerate(g)});
        if p:break
    else:raise ValueError('no path')
    sel=dict(record=n,path=p,live=[1,3,5,6,7,8]);(T/'ramsey_slide_live_column_commit.json').write_text(json.dumps(sel,indent=1)+'\n');P=set(p);V=sorted(set(range(22))-P);F=[{j for j in P if row>>j&1} for row in g];opts={x:[m for m in range(16) if all(not any(check(make(p,F,[x],[m],0,c),1).values()) for c in (4,6))] for x in V};inform=[];counts=[0,0,0]
    for x,y in combinations(V,2):
        rows=[]
        for s,t in product(opts[x],opts[y]):
            out={}
            for color in [0,1]:
                if any(any(check(make(p,F,[x,y],[s,t],color,c),1).values()) for c in (4,6)):continue
                out[color]=check(make(p,F,[x,y],[s,t],color,4,True),1)
            if not out:continue
            states={not any(w.values()) for w in out.values()};counts[2 if len(states)>1 else int(True in states)]+=1
            if len(states)>1:rows.append(dict(masks=[s,t],by_color=out))
        if rows:inform.append(dict(pair=[x,y],contexts=rows))
    A.write_text(json.dumps(dict(selection=sel,counts=counts,pairs=inform),indent=1)+'\n');print(sel,counts,[(i['pair'],len(i['contexts'])) for i in inform],flush=True)

def decide():
    r=json.loads(A.read_text());sel=r['selection'];p=sel['path'];P=set(p);I=set(range(22));vs=I-P;src=decode((CAT/'r37_22.g6').read_text().splitlines()[sel['record']]);res=[];actual=lambda i,j:(src[i]>>j)&1
    def valid(g):return not any(check({i:{j for j in I if g[i]>>j&1} for i in I},1).values())
    assert valid(src)
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'sat.exe';subprocess.run(['rustc','--edition=2021','-O',str(Path(__file__).with_name('ramsey_footprint_dpll.rs')),'-o',str(exe)],check=True)
        for item in r['pairs']:
            x,y=item['pair'];ans={}
            for full in (False,True):
                live=P if full else {p[c-1] for c in sel['live']};edges=list(combinations(sorted(I),2));unknown=[e for e in edges if set(e)<=vs or (set(e)&vs and set(e)&(P-live) and not set(e)&{x,y})];index={e:1<<n for n,e in enumerate(unknown)};cl={};
                for size,sign,blocked in [(3,'-',0),(7,'+',1)]:
                    raw=set();
                    def visit(v,pool,m):
                        if len(v)==size:raw.add(m);return
                        for t,j in enumerate(pool):
                            if len(pool)-t<size-len(v):break
                            add=0
                            for i in v:
                                if (i,j) in index:add|=index[i,j]
                                elif actual(i,j)==blocked:break
                            else:visit(v+[j],pool[t+1:],m|add)
                    visit([],list(range(22)),0);assert 0 not in raw;cl[sign]=sorted(raw,key=lambda z:(z.bit_count(),z))
                # Propagate known singleton clauses before subsumption, so the search sees the same reduced problem as the direct footprint compiler.
                force=('-','+')[not actual(x,y)];cl[force].insert(0,index[x,y]);sr=sb=0;impossible=False
                while True:
                    out={};rr=bb=0
                    for sign,yes,no in [('+',sr,sb),('-',sb,sr)]:
                        reduced=sorted({m&~no for m in cl[sign] if not m&yes},key=lambda z:(z.bit_count(),z));lst=[]
                        for m in reduced:
                            if m==0:impossible=True;break
                            if not any(c&m==c for c in lst):lst.append(m)
                            if m.bit_count()==1:
                                if sign=='+':rr|=m
                                else:bb|=m
                        out[sign]=lst
                    if impossible or rr&bb:impossible=True;break
                    if not rr|bb:break
                    sr|=rr;sb|=bb
                if impossible:ans[str(full)]=dict(opposite=False,nodes=0);continue
                for sign,mask in [('+',sr),('-',sb)]:out[sign]+=[1<<k for k in range(len(unknown)) if mask>>k&1]
                k=unknown.index((x,y));inp=f'{len(unknown)}\n{k}\n'+''.join(f'{sign} {m}\n' for sign in ('+','-') for m in out[sign]);ls=subprocess.run([str(exe),'first'],input=inp,text=True,capture_output=True,timeout=120,check=True).stdout.splitlines();assert ls[-1].startswith('done ');rec=dict(opposite=len(ls)>1,nodes=int(ls[-1].split()[1]));ans[str(full)]=rec
                if rec['opposite']:
                    mask=int(ls[0].split()[3]);g=src.copy();diff=[]
                    for n,(i,j) in enumerate(unknown):
                        if (mask>>n&1)!=actual(i,j):g[i]^=1<<j;g[j]^=1<<i;diff.append((i,j))
                    assert valid(g) and (x,y) in diff;rec['difference']=diff;F=[{j for j in P if a>>j&1} for a in g]
                    for c in item['contexts']:
                        val=g[x]>>y&1;s,t=c['masks'];assert all(not any(check(make(p,F,[x,y],[s,t],val,cut),1).values()) for cut in [4,6]);assert check(make(p,F,[x,y],[s,t],val,4,True),1)==c['by_color'][str(val)]
            res.append(dict(pair=[x,y],actual=actual(x,y),ncontexts=len(item['contexts']),reduced=ans['False'],full=ans['True']));print(res[-1],flush=True);R.write_text(json.dumps(dict(selection=sel,decisions=res),indent=1)+'\n')
if __name__=='__main__':(decide if sys.argv[1:] else select)()
