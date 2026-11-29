"""A source-side veto for a fixed exterior: every old vertex must have final red degree <=6. Compute the minimum number of new red contacts on its singleton problem; never use the multi-site verdict to set that minimum."""
from ramsey_path_square_four_port import CAT,T,decode,json,check,cliques,combinations
from collections import Counter

def run():
    loc=json.loads((T/'ramsey_square_exterior_interface.json').read_text());cap=json.loads((T/'ramsey_square_exterior_capacity.json').read_text());sel=loc['selection'];p=sel['path'];g=decode((CAT/sel['catalogue']).read_text().splitlines()[sel['record']]);V=cap['viable'];ports={int(j):{p[c-1] for c in row} for j,row in loc['ports'].items()};base={v:{j for j in p if g[v]>>j&1} for v in p};base.update(ports)
    for j,row in ports.items():
        for v in row:base[v].add(j)
    fs=cliques(base,6,False);minimum={v:sum(v in row for row in ports.values()) for v in p};
    for i in V:
        old={v for v in p if g[i]>>v&1};allow=[j for j,row in ports.items() if not row&old];minimum[i]=next(k for k in range(len(allow)+1) if any(all((old|set(opt)).intersection(q) for q in fs) for opt in combinations(allow,k)))
    blocks=[set(r['sites']) for r in cap['minimal_infeasible']];counts=Counter();expl={};miss=None
    for k in range(11):
        for v in combinations(V,k):
            S=set(v);old=set(p)|S;excess={i:sorted(j for j in old if g[i]>>j&1) for i in old if sum(g[i]>>j&1 for j in old)+minimum[i]>6};impossible=any(B<=S for B in blocks);assert impossible or not excess;counts['degree veto' if excess else 'uncaught infeasible' if impossible else 'feasible']+=1
            if S in blocks:expl[str(sorted(S))]=excess
            if not excess and impossible and miss is None:miss=v
    star=[1,5,8,21];old=set(p)|set(star);center=21;leaves=sorted(j for j in old if g[center]>>j&1);assert leaves==[0,1,4,5,8,16] and all(not g[x]>>y&1 for x,y in combinations(leaves,2));empty=[3,center,*ports];assert 3 not in set.union(*ports.values()) and not g[21]>>3&1;assert all(21 not in r for r in ports.values());
    out=dict(parent=sel,single_minimum_new_red=minimum,degree_veto_counts=counts,minimal_block_explanations=expl,quartet=dict(retained=star,center=center,old_red_neighbors=leaves,no_new_contact_blue_seven=empty,admissible_single_contacts=next(r['allowed'] for r in loc['singles'] if r['site']==center)));(T/'ramsey_square_degree_certificate.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
if __name__=='__main__':run()
