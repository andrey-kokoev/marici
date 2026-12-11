"""Local alternatives to the first doubled-position write at order 14.
The row selectors take only the live prefix and earlier eight-set. The
separate reachability control uses the previously found ordinary distance
pattern, not its coordinates, final matrix, or exceptional edge signs."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_source_boundary_write import pivot,pentagon_bags,exterior_path,inherited_tip,append_rows
from search_seed_ring42_path import initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,finish,schedule_45
from verify_seed_ring42_path import verify

def writes(g,earlier):
    p=pivot(g);N=g[p];H=set(range(len(g)))-N-{p};bags=pentagon_bags(g,N);single=set.union(*(bag for bag in bags if len(bag)==1));iso,=[u for u in single if not g[u]&single];base={p}|H|(N&g[iso]);tip=inherited_tip(g,earlier)
    bag,=[bag for bag in bags if len(bag)==2 and len(bag&g[tip])==1];mate,=bag-g[tip];one=base-{mate}
    path=exterior_path(g,H);next_to_tip,=g[tip]&path;middle,=(g[next_to_tip]&path)-{tip};both={p}|(H-{middle})|(g[middle]&N)
    return base,one,both

if __name__=='__main__':
    p,_=two_arm_step(initial_pair());eight,c,u=shared_square(p,(0,1));spoke=spoke_layer(eight,c,u);A=set(range(len(eight)));g=append_rows(spoke,[entry_row(spoke,set(range(len(p))),A,(3,5))[0]]);base,one,both=writes(g,A)
    perm=list(range(len(g)));Random(173).shuffle(perm);pi=lambda S:{perm[i] for i in S};h=[set() for _ in g]
    for i,r in enumerate(g):h[perm[i]]=pi(r)
    assert writes(h,pi(A))==tuple(pi(r) for r in (base,one,both))
    here=Path(__file__).parent;ref=json.loads((here/'seed_ring42_path.json').read_text());D=frozenset(ref['ordinary_first_distances']);assert both==set(ref['first_contacts_per_row'][14]);print('literal replay drops',sorted(base-both),'tip-only drops',sorted(base-one))
    answers={}
    for i in [None,*range(len(g))]:
        row=base if i is None else base^{i}
        try:src=append_rows(g,[row])
        except AssertionError:answers[i]='illegal';continue
        z=finish(D,src);answers[i]=bool(z)
        if z and row==one:
            order,h=z;size,seq=schedule_45(h,src);data={'orders':[5,8,13,14,size,42],'ordinary_first_distances':sorted(D),'ring_coordinates_in_write_order':[order[i] for i in seq],'first_contacts_per_row':[[i for i in range(j) if seq[i] in h[seq[j]]] for j in range(42)]};out=here/'spoke_tip_split_42.json';out.write_text(json.dumps(data,indent=2)+'\n');verify(out);print('new path stages',data['orders'])
    print('no edit / all single edits',answers);assert answers[None] is False and {i for i,a in answers.items() if a is True}=={3,4}
