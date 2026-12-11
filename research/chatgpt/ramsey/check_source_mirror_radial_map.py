"""Two incidence-preserving ways to map the reflected carrier to the radial carrier.
Test geometry before reading any pair colors. The original seed maps identically.
"""
from collections import Counter
from check_cga_isolated_root import shape,axes,flip
from check_unfitted_rotation_alignment import orbit


def norm(z):return sum(x*x for x in z)

def audit():
    radial={(0,0)}.union(*(orbit(z) for z in shape[1:]))
    births=[[(z,flip(z,s)) for z in shape if flip(z,s) not in shape] for s in axes]
    live=list(shape)+[u for copy in births for _,u in copy];assert len(set(live))==len(live)==17
    # Allow even independent exponents per birth, a superset of all mirror-index choices.
    need=Counter(map(norm,shape));need.update(norm(z) for copy in births for z,_ in copy)
    print('squared radius: source occurrences vs radial slots',[(n,need[n],sum(norm(v)==n for v in radial)) for n in sorted({norm(v) for v in radial})]);
    for i,copy in enumerate(births):
        fits=[]
        for sign in [1,-1]:
            # A Euclidean isometry fixing the two hinge points is identity or hinge reflection.
            points=set(shape) if sign==1 else {flip(z,axes[i]) for z in shape}
            fits.append(points<=radial)
        print('mirror',i+1,'seed image and reflected image both fit?',fits)

if __name__=='__main__':audit()
