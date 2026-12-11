"""Project the motor image of a segment midpoint back to its supporting line."""
from fractions import Fraction as F
from collections import defaultdict
from check_midpoint_motor import axes, reflect, motor_input, audit_cases


def parameter(e,origin):
    u,v=e
    a,b,m=motor_input(e,origin)
    z=reflect(reflect(m,axes[a]),axes[b]); x,y=v[0]-u[0],v[1]-u[1]
    return F((z[0]-u[0])*x+(z[1]-u[1])*y,x*x+y*y)


def run():
    origin,truth=audit_cases(); hits=0;groups=defaultdict(dict)
    for e,col in truth.items():
        t=parameter(e,origin);assert parameter(e[::-1],origin)==1-t
        hits+=((t<0 or t>1)==col)
        # Retain the exact parameter (oriented by mirror order) and both mirror IDs.
        u,v=sorted(e,key=lambda p:origin[p][1]);i,j=[origin[p][1] for p in (u,v)]
        groups[i,j,parameter((u,v),origin)].setdefault(col,e)
    print('correct:',hits,'/',len(truth))
    for e in [((-1,4),(2,3)),((0,3),(1,4))]:print(e,'t:',parameter(e,origin),'required:',truth[e])
    mixed=[(k,g) for k,g in groups.items() if len(g)==2]
    print('same mirrors and exact directed parameter:',len(mixed),'mixed groups')
    down=((2,2),(2,1));up=((2,2),(2,3))
    for e,expected in [(down,True),(up,False)]:
        assert parameter(e,origin)==0 and truth[tuple(sorted(e))]==expected
        assert tuple(origin[p][1] for p in e)==(1,2)
    print('same foot at (2,2): down red; up blue')

if __name__=='__main__':run()
