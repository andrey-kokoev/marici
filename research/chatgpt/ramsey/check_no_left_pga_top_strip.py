"""Exact PGA strip read for the five forced signs in the gP/dP contact class."""
from fractions import Fraction as F
from check_slant_hinges_free_cut import geom,k


def point(q):return tuple(c[0] for c in q)
def sq(p,q):return sum((x-y)**2 for x,y in zip(p,q))
def join(p,q):
    x,y=p;u,v=q
    return y-v,u-x,x*v-y*u

def run():
    poly,g=geom(k);p,q=poly[:2]
    assert sq(point(g(0,p)),point(g(1,p)))-sq(point(p),point(q))==4*(7-4*k)/(1+k*k)
    poly,g=geom(F(7,4));p,q,r,s,n=poly;a,b,c=join(point(g(2,q)),point(g(0,p)));w=sq(point(q),point(r));assert (a,b,c)==(4,2,-16)
    sites=[g(0,p),g(0,s),g(0,n),g(1,p),g(1,q)];dist=[]
    for site in sites:
        x,y=point(site);dist.append((a*x+b*y+c)**2/(a*a+b*b))
    assert all(v!=w for v in dist) and [v>w for v in dist]==[False,False,True,False,True];print('squared offsets:',dist,'squared width:',w)

if __name__=='__main__':run()
