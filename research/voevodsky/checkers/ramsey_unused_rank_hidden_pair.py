"""Mask exactly the old exterior pair link on a retained parent; compare admissible colors in identical sheet, path and contact contexts. Check the two path-only templates before treating either as an actual six."""
from ramsey_path_square_four_port import CAT,T,decode,check,combinations,json
from itertools import product
from collections import Counter,defaultdict

def run():
    prior=json.loads((T/'ramsey_unused_rank_continuation.json').read_text());sel=prior['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);V=sorted(set(range(len(g)))-set(p));ports=[22,23,24,25];opts=defaultdict(list)
    for rec in prior['contexts']:opts[rec['x']].append(rec['contacts'])
    # Common neighbors in either pre-edit square prohibit red for the hidden link; every retained single-site restriction was checked in iteration 1.
    pathsets=[{p[i-1] for i in t} for t in [(1,3,5,8),(1,3,6,8)]];ct=Counter();examples={};first=None;actual=Counter();eligible=0
    def make(x,y,s,t,edge,k,post=False):
        vs=p+[x,y];h={i:{j for j in vs if g[i]>>j&1} for i in vs};
        for i,j in [(x,y),(y,x)]:
            if edge:h[i].add(j)
            else:h[i].discard(j)
        for b,(j,row) in enumerate(zip(ports,[(1,5,8),(2,5,8),(1,k,8),(2,k,7 if post else 8)])):
            h[j]={p[i-1] for i in row}|({x} if j in s else set())|({y} if j in t else set());
            for i in h[j]:h[i].add(j)
        return h
    for x,y in combinations(V,2):
        for s,t in product(opts[x],opts[y]):
            answers={};templates=[sorted(q|{x,y}) for q in pathsets if 25 not in s+t and all(not ((g[x]|g[y])>>i&1) for i in q)];
            for edge in [0,1]:
                if any(any(check(make(x,y,s,t,edge,k),1).values()) for k in [4,6]):continue
                post=check(make(x,y,s,t,edge,4,True));expected=[] if edge else [sorted(w+[25]) for w in templates];assert sorted(post['blue'])==sorted(expected);answers[edge]=post
            if not answers:continue
            eligible+=1;sig={bool(a['blue']) for a in answers.values()};category=('ambiguous' if len(sig)>1 else 'forced_blue_seven' if True in sig else 'no_blue_seven');ct[category]+=1;common=sorted((make(x,y,s,t,False,4)[x]&make(x,y,s,t,False,4)[y]));
            if category=='forced_blue_seven':assert common and set(answers)=={0};
            item=dict(sites=[x,y],contacts=[s,t],admissible=answers,templates=templates,common=common);examples.setdefault(category,item);col=(g[x]>>y)&1
            if col in answers:actual[category,bool(answers[col]['blue'])]+=1
            if (x,y,s,t)==(1,5,[24],[23]):first=item
    assert first and set(first['admissible'])=={0,1};original_pair=[i for i in range(len(g)) if (g[1]&g[5])>>i&1];out=dict(selection=sel,path_column_templates=[[1,3,5,8],[1,3,6,8]],eligible=eligible,counts=ct,record0_counts={str(k):v for k,v in actual.items()},examples=examples,first_intervention=first,full_parent_common_neighbors_for_1_5=original_pair);(T/'ramsey_unused_rank_hidden_pair.json').write_text(json.dumps(out,indent=1)+'\n');print('counts',eligible,ct,actual,'first',first,'full common',original_pair,'forced',examples.get('forced_blue_seven'))
if __name__=='__main__':run()
