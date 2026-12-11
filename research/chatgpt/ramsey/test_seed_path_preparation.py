from itertools import combinations
from check_square_incidence_lift import select_band
from check_square_role_filter import square_roles
from check_band_entry import select_contacts
from check_seed_boundary_batch import boundary_batch
from check_seed_path_preparation import path_preparation
from check_source_boundary_write import append_rows
from check_pivot_preparation import prepare,marks
from check_pivot_reservation_write import write_batch
from ramsey_forward_constructor import forward_stages
from ramsey_batch_links import wire_footprints


def test_preparation():
    _,_,g=forward_stages(3,4,2);A=set(range(8));edge=(0,1)
    for S in (set(range(5)),{0,1,2,4,6}):
        f=select_band(g,edge,S)
        for target in ((3,5),(4,4)):
            first=target[0]<4;rs,_=square_roles(g,f,(3,4),target)
            src,_=wire_footprints(g,list(rs.values()),target);p=len(src)
            ids=dict(zip(rs,range(8,p),strict=True));old,w=select_contacts(g,S,rs,first)
            hit=old|{ids[k] for k in w};V=set(range(p))
            h,_=wire_footprints(src,[hit if first else V-hit],(4,5))
            base,*_=boundary_batch(h,p,S,edge,f,ids,first)
            out,rows,blocked,defaults,tr=path_preparation(base,p,f,S,edge,first)
            assert set(rows)==({'exterior','seed'} if first else {'exterior'})
            assert set(blocked)==(set() if first else {'seed'})
            if not first:assert blocked['seed'][-1][0]=='conflict'
            # Only now compare the complete prefix and run the existing final write.
            ref=base
            while list(marks(ref)):
                _,row,_=prepare(ref);ref=append_rows(ref,[row])
            assert out==ref
            _,matrix,_=write_batch(out);assert len(matrix)==24*23//2
            for count,color in [(4,True),(5,False)]:
                assert not any(all(matrix[e]==color for e in combinations(q,2)) for q in combinations(range(24),count))
            print(target,sorted(S),'defaults',defaults,'internal',tr)

if __name__=='__main__':test_preparation()
