"""Select certificate 123 by congruence with the live seed edge QR.
No SAT, no relation lookup for the selector, and no numerical tolerance.
"""
import json
from check_three_hinge_defaults import FILE,obligations,family
from check_slant_hinges_free_cut import geom,k


def difference(p,g):
    def squared(x,y):return sum((s[0]-t[0])**2 for s,t in zip(x,y))
    return squared(g(1,p[0]),g(2,p[2]))-squared(p[1],p[2])


def check():
    # This identity also shows that no congruence point was missed by the
    # earlier partition for the observations. Side length is 2 in this chart.
    assert difference(*geom(k))==4*(k-1)*(k+1)*(2*k-1)/(1+k*k)
    hs=(1,2,3); lists=json.loads(FILE.read_text())['123']['positive']
    assert len(lists)==2
    def congruent(p,g):return difference(p,g)==p[0][0][0] # field zero
    for equal,row in family(hs,tag=congruent):
        positive=set(lists[int(equal)])
        assert all(any((s in positive)==(c==1) for s in ss) for c,ss in obligations(hs,[row]))
    print('QR congruence selects a valid list on every cut with no right mirror.')

if __name__=='__main__':check()
