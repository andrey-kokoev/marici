from check_square_incidence_lift import select_band
from check_square_role_filter import square_roles
from check_band_entry import select_contacts
from check_seed_boundary_batch import boundary_batch
from check_source_boundary_write import source_step,append_rows
from check_pivot_preparation import marks,prepare
from check_pivot_reservation_write import write_batch
from ramsey_forward_constructor import forward_stages
from ramsey_batch_links import wire_footprints


def test_boundary_batch():
    _,_,g=forward_stages(3,4,2);A=set(range(8));edge=(0,1)
    for S in (set(range(5)),{0,1,2,4,6}):
        f=select_band(g,edge,S)
        for target in ((3,5),(4,4)):
            first=target[0]<4
            rs,_=square_roles(g,f,(3,4),target)
            src,_=wire_footprints(g,list(rs.values()),target)
            ids=dict(zip(rs,range(8,len(src)),strict=True))
            old,w=select_contacts(g,S,rs,first);hit=old|{ids[k] for k in w}
            V=set(range(len(src)));h,_=wire_footprints(src,[hit if first else V-hit],(4,5))
            out,keys,blocked,tr=boundary_batch(h,len(src),S,edge,f,ids,first)
            assert (len(keys),len(blocked),len(tr.forced),len(tr.copies))==((3,0,2,1) if first else (1,2,0,0))
            # Reference check AFTER construction, allowing for copy names.
            ref=source_step(h,earlier=A);n=len(h);prefix=set(range(n))
            perm={i:i for i in prefix}
            for i in range(n,len(out)):
                j,=[j for j in range(n,len(ref)) if out[i]&prefix==ref[j]&prefix];perm[i]=j
            assert set(perm.values())==set(range(len(ref))) and all({perm[j] for j in r}==ref[perm[i]] for i,r in enumerate(out))
            while list(marks(out)):
                _,row,_=prepare(out);out=append_rows(out,[row])
            _,matrix,_=write_batch(out);assert max(j for i,j in matrix)==23

if __name__=='__main__':
    test_boundary_batch();print('Both boundary batches, reflections and downstream writes passed.')
