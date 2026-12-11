"""Construct two legal relations at once on two full two-hinge families.
Check the obstruction to using this single host on the generic no-left cut.
Uses exact geometry; no SAT solver, default signs, or input peak table.
"""
from itertools import combinations
from check_hinge_pivots import family
from check_slant_hinges_free_cut import observations,k

V=set(range(17)); residues={x*x%17 for x in V-{0}}

def sign(i,j):return 1 if (i-j)%17 in residues else 2

def realizable(t,n):
    # Affine normalization: translation and division by the marked
    # difference put P,Q at 0,1. If that difference is a nonsquare this
    # also cancels the global sign reversal, since PQ is observed positive.
    assert t[0,1]==1
    def extend(seen):
        if len(seen)==n:return True
        unused=V-set(seen.values())
        def options(i):return [x for x in unused if all(t[tuple(sorted((i,j)))] in (0,sign(x,y)) for j,y in seen.items())]
        _,i,opts=min((len(opts),i,opts) for i in set(range(n))-seen.keys() for opts in [options(i)])
        return any(extend(seen|{i:x}) for x in opts)
    return extend({0:0,1:1})


def check():
    assert all(len({sign(i,j) for i,j in combinations(f,2)})==2 for f in combinations(V,4))
    recipes=[((0,3),[4,6,7,16,0,10,3,1,5,14,15],False,(4,4,0)),
             ((2,3),[12,0,3,13,2,9,15,10,1,4,16],True,(1,1,3))]
    for hs,labels,invert,key in recipes:
        assert len(set(labels))==len(labels)
        for obs,n,idx in family(hs):
            edges=list(combinations(range(n),2)); pivot=idx[key]; assert not obs[pivot]
            assert {labels[i] for i in edges[pivot]}=={0,1}
            for cell,(i,j) in zip(obs,edges):
                c=sign(labels[i],labels[j]);assert cell in (0,3-c if invert else c)
        common={z for z in set(labels)-{0,1} if sign(0,z)==sign(1,z)==2}
        assert all(sign(x,y)==1 for x,y in combinations(common,2))
        print(hs,'opposite common neighbors:',sorted(common))
    xs,t=observations(k,(0,1,2));assert not realizable(t,len(xs))
    print('The generic no-left observations do not embed, even before the pivot change.')

if __name__=='__main__':check()
