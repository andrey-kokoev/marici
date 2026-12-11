"""Test whether the composed involutions exchange the projected mark. No target table."""
from collections import Counter
from itertools import combinations
from check_harmonic_mark_range import range_data, det, harmonic, pencil_pairs


def classify(p,q,mark,lines):
    x,y,a,b=range_data(p,q,mark,lines)
    def k(t):return harmonic(*a,harmonic(*b,t))
    (s,t),(u,v)=k((1,0)),k((0,1))  # columns of an invertible range map
    assert s*v-u*t != 0
    identity=t==u==0 and s==v
    kind='identity' if identity else 'order two' if s+v==0 else 'other'
    if det(x,y)==0:return kind,'coincident mark'
    if det(k(x),y)==det(k(y),x)==0:
        assert kind=='order two';return kind,'exchange'
    if det(k(x),x)==det(k(y),y)==0:return kind,'fix both'
    return kind,'neither'


if __name__=='__main__':
    v=((-1,0),(1,0),(1,1),(0,2),(-1,2));lines=pencil_pairs(v);mark=v[:2]
    results={e:classify(*e,mark,lines) for e in combinations(sorted(lines),2)}
    assert len(results)==136 and all(val==classify(*e[::-1],mark,lines) for e,val in results.items())
    print('map type:',Counter(k for k,r in results.values()))
    print('mark test:',Counter(r for k,r in results.values()))
    print('nonidentity involutions:',[(e,r) for e,(k,r) in results.items() if k=='order two'])
