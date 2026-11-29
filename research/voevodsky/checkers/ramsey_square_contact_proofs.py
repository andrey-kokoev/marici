"""A blue seven in the all-optional-blue graph names exactly which optional links can break it. Exclude any pair that would form a red triangle. Replay unit propagation or one forced case split; preserve source cliques for each clause."""
from ramsey_path_square_four_port import CAT,T,decode,cliques,combinations,json

def run():
    r=json.loads((T/'ramsey_square_exterior_interface.json').read_text());cap=json.loads((T/'ramsey_square_exterior_capacity.json').read_text());sel=r['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);ports={int(j):{p[c-1] for c in w} for j,w in r['ports'].items()};blocks=[]
    for case in cap['minimal_infeasible']:
        S=case['sites'];old=set(S+p);H={x:{y for y in old if g[x]>>y&1} for x in old};H.update({j:v.copy() for j,v in ports.items()});
        for j,v in ports.items():
            for x in v:H[x].add(j)
        E={};forbidden={}
        for x in S:
            for j in ports:
                mids=H[x]&H[j]
                if mids:forbidden[x,j]=min(mids)
                else:E[x,j]=1+len(E)
        C={}
        for q in cliques(H,7,False):
            Q=set(q);k=tuple(sorted(i for (x,j),i in E.items() if x in Q and j in Q));C.setdefault(k,dict(blue=q))
        for (x,j),(y,k) in combinations(E,2):
            if j==k and y in H[x]:C[tuple(sorted([-E[x,j],-E[y,k]]))]=dict(red=[x,y,j])
        # Drop clauses implied by smaller ones. This changes neither satisfiability nor the triangle/blue witnesses retained.
        raw=sorted(C,key=lambda c:(len(c),c));cla=[]
        for c in raw:
            if not any(set(l)<=set(c) for l in cla):cla.append(c)
        def unit(cla,A):
            A=A.copy();history=[]
            while True:
                fixed=False
                for c in cla:
                    if any(i in A for i in c):continue
                    unset=[i for i in c if -i not in A]
                    if len(unset)>1:continue
                    history.append((c,unset));
                    if not unset:return True,A,history
                    A.add(unset[0]);fixed=True;break
                if not fixed:return False,A,history
        def proof(K,depth,A):
            ok,B,h=unit(K,A)
            if ok:return dict(steps=h)
            if depth:
                for v in E.values():
                    if v in B or -v in B:continue
                    l=proof(K,depth-1,B|{v});
                    if l is None:continue
                    rr=proof(K,depth-1,B|{-v});
                    if rr is not None:return dict(steps=h,split=v,red=l,blue=rr)
        for depth in range(4):
            cert=proof(cla,depth,set());
            if cert is not None:break
        if cert is not None:
            # Greedily prune premises while preserving this depth bound, then rederive proof from retained premises only.
            for c in reversed(cla[:]):
                test=[q for q in cla if q!=c]
                if proof(test,depth,set()) is not None:cla=test
            cert=proof(cla,depth,set())
        rec=dict(sites=S,variables={v:e for e,v in E.items()},unavailable=[[x,j,m] for (x,j),m in forbidden.items()],clauses=[dict(literals=c,**C[c]) for c in cla],depth=(depth if cert else None),proof=cert);blocks.append(rec);print(S,'clauses',len(cla),'depth',rec['depth']);
        if S==[5,10,13]:print(rec)
    (T/'ramsey_square_contact_proofs.json').write_text(json.dumps(blocks,indent=1)+'\n')
if __name__=='__main__':run()
