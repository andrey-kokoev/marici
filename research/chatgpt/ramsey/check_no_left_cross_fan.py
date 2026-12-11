"""Build each right-to-slant column from signs that are already available."""
import sys
from pathlib import Path
from check_no_left_seed_slant import seed_rows,verify
from check_slant_hinges_free_cut import geom,k
from check_no_left_marked_arms import strips

FILE=Path(__file__).with_name('no_left_cross_fan.json')

def cross_rows():
    p,g=geom(k);right=[i for i,x in enumerate(p) if g(0,x)!=x]
    origin=0
    # Interior projection onto PQ selects one moving seed vertex.
    mid,=set(right).intersection(strips()[1][1])-{origin}
    vertical,=[i for i in right if i!=origin and p[i][0]==p[origin][0]]
    rs=seed_rows()
    for first_positive,ns,t,_ in rs:
        for j in (10,11,14):
            for i in right:
                e=(5+i,j)
                if t[e]:continue
                if j==10:pos=i==vertical and first_positive
                else:
                    blocked=t[5+mid,10]==1 or (j==10+vertical and t[1,j]==2)
                    pos=i!=mid or not blocked
                t[e]=1 if pos else 2
        assert all(t[5+i,j] for i in right for j in (10,11,14))
    return rs

def run(build):
    verify(cross_rows(),FILE,build)
    print('Three right-to-slant columns verified in all 16 classes.')

if __name__=='__main__':run('--build' in sys.argv)
