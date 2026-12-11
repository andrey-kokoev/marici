"""Trial continuation: use the old solution as the next radius centre.
Restrict to the recovered bisector, then take the solution inside the rim.
Neither the next contacts nor a target graph enter the selector."""
from check_order7_comparison_return import read_comparison
from check_first_pga_pentagon_center import elem,sub,mul,conj,norm
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square

Z=elem([]); ONE=elem([1]); TWO=elem([2]); FOUR=elem([4])

def add(x,y):return sub(x,sub(Z,y))


def trial(points,first,mark):
    a,b=read_comparison(first,mark)
    leaf,=[i for i,r in first.items() if len(r)==1]; latest,=first[leaf]
    old,=(first[a]&first[b])-{latest}
    # Chart: O=0, unit circumradius. All three points are on the bisector.
    axis=points[old];s2=norm(sub(points[mark[0]],points[mark[1]]))
    assert norm(axis)==ONE and points[leaf]==Z
    assert norm(sub(axis,points[a]))==norm(sub(axis,points[b])) and norm(points[a])==norm(points[b])
    # X = (1 +/- s) axis, s positive with s^2=s2. For X to meet a point Y
    # by distance, |axis-Y|^2 +/- s*2Re((axis-Y)conj(axis)) must vanish.
    # If the squared equation fails, neither root can give the side length.
    rows=[]
    for sign in (-1,1):
        contacts=set()
        for i,v in points.items():
            d=sub(axis,v);c=norm(d);z=mul(d,conj(axis));l=add(z,conj(z))
            if c==Z: contacts.add(i)
            else: assert mul(c,c)!=mul(s2,mul(l,l)), 'requires signed root test'
        # 0<s<2 (a non-diametral chord), so both candidates are off the rim.
        contacts.add(leaf);rows.append(contacts)
    return old,rows


def audit():
    seed,_=two_arm_step(initial_pair());mark=(0,1);ref,_,_=shared_square(seed,mark)
    cycle=list(mark)
    while len(cycle)<5:
        v,=seed[cycle[-1]]-{cycle[-2]};cycle.append(v)
    p={v:elem([0]*k+[1]) for k,v in enumerate(cycle)};p[5]=Z;p[6]=sub(p[0],sub(p[3],p[2]))
    V=set(p);first={i:{j for j in V-{i} if norm(sub(p[i],p[j]))==norm(sub(p[0],p[1])) or
                   (Z in (p[i],p[j]) and norm(p[i])!=ONE and norm(p[j])!=ONE)} for i in V}
    old,rows=trial(p,first,mark);assert rows==[ref[7]&V]*2
    print('radius centre',old,'inward and outward first contacts',rows)

if __name__=='__main__':audit()
