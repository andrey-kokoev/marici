"""Complete the seed-to-slant block using only lengths and the first sign."""
from pathlib import Path
import sys
from check_no_left_marked_arms import arm_rows,verify

FILE=Path(__file__).with_name('no_left_seed_slant.json')


def seed_rows():
    rs=arm_rows()
    for bit,ns,t,c in rs:
        # Only dP and older sites enter the length tests. The preview is
        # carried by the already fixed N/gP sign, not by a new observation.
        side=(8,10) in c
        end_hits=sum(z in c for z in [(5,10),(9,10),(3,4,1)])
        assert end_hits<=1
        for e,neg in [((1,10),bit and not side),((4,10),bit),
                      ((4,11),True),((1,14),bool(end_hits))]:
            t[e]=t[e] or (2 if neg else 1)
        assert all(o for (i,j),o in t.items() if i<5 and 10<=j<15)
    return rs

def run(build):
    verify(seed_rows(),FILE,build)
    print('All seed-to-slant pairs assigned on all 16 classes; N/gN stays free.')

if __name__=='__main__':run('--build' in sys.argv)
