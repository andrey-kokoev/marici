"""Capacity of the two catalogue fits with a forced second mate link."""
from check_mate_batch_symmetry import g,H,orig,wire_footprints
from check_batch_a_capacity import capacity,hosts,Path,sys,combinations
from check_pivot_preparation import marks

def graphs():
    for (j,i),a,b in [((15,4),{5,8,9,12},{5,7,8,9,11}),((16,3),{7,8,9,11,12},{5,8,9,12})]:
        rows=[orig[0],orig[1]-H|a,orig[2]-H|b];rows[j-14].remove(i);h,tr=wire_footprints(g,rows,(4,5));assert tr.forced[15,16][0] is False;yield (i,j),h
if __name__=='__main__':
    G=list(hosts(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'))
    for edge,h in graphs():
        print('omission',edge,'marks',list(marks(h)));best=capacity(h,sys.argv[1]);n,ix,mp,extra=max(best.values());host=G[ix];S=mp+extra
        for k,b in [(4,True),(5,False)]:assert not any(all(bool(host[u]>>v&1)==b for u,v in combinations(q,2)) for q in combinations(S,k))
        print('checked witness:',n,ix,mp,extra)
