"""Source-address refinement of directed readouts; same predicate at every stage."""
from itertools import combinations
from ramsey35_split_readout import grow, solve_labels
from ramsey34_directed_readout_growth import key

def mixed(a,b):return (a<0)!=(b<0)
def double(a,b):
    x,y=sorted((abs(a),abs(b)));return y==2*x

def run(n):
    h=grow(n);edges=list(combinations(h,2));idx={e:i for i,e in enumerate(edges)}
    cs=[(s,[idx[e] for e in combinations(q,2)]) for s in (3,5) for q in combinations(h,s)]
    for name,extra in [('base',lambda a,b:0),('mixed',mixed),('double',double),('mixed OR double',lambda a,b:mixed(a,b) or double(a,b)),('two bits',lambda a,b:(mixed(a,b),double(a,b)))]:
        ls=[(key(*e),extra(*e)) for e in edges]; r=solve_labels(ls,cs)
        print(n,name,len(set(ls)),'pass' if r is not None else 'fail',flush=True)
        if n==11 and name=='two bits':
            for e in [(-1,5),(-2,-4)]:
                bucket=[x for x in edges if key(*x)==key(*e) and extra(*x)==extra(*e)];assert bucket==[e]
if __name__=='__main__':
    for n in (11,12,13):run(n)
