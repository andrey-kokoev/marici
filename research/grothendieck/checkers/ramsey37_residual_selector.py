"""PORT-CONT-03. Inputs: labelled core and surviving links only. Stop at first finish per link."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from ramsey37_pair_pruning import data, stages


def run(code):
    S,E,fours=data(code)
    links=list(stages(S,E,fours))[2]
    neighbors=[0]*len(S)
    for i,j in links:
        neighbors[i]|=1<<j; neighbors[j]|=1<<i
    faces={0}
    for s in S:
        t=s
        while t:
            faces.add(t);t=(t-1)&s
    assert max(map(int.bit_count,faces))==5
    # A face of size q requires q-2 hits from the four ports.
    tests=[(q,sum(1<<i for i,s in enumerate(S) if s&q)) for q in sorted(faces) if q.bit_count()>2]
    tries=Counter();first=None
    for i,j in sorted(links):
        pair=(1<<i)|(1<<j); common=neighbors[i]&neighbors[j]
        deficits=[(q.bit_count()-2-(h&pair).bit_count(),h) for q,h in tests]
        third=common
        for attempt in range(1,common.bit_count()+1):
            bit=third&-third;third^=bit;k=bit.bit_length()-1
            last=common&neighbors[k]
            for deficit,h in deficits:
                need=deficit-bool(h&bit)
                if need>1:last=0;break
                if need==1:last &= h
                if not last:break
            if last:
                l=(last&-last).bit_length()-1
                rows=[S[x] for x in (i,j,k,l)]
                assert all(q.bit_count()+sum(not q&r for r in rows)<=6 for q in faces)
                tries[attempt]+=1
                if first is None:first=(i,j,k,l)
                break
        else:raise AssertionError(('no finish',i,j))
    print('links',len(links),'attempt histogram',sorted(tries.items()),'first witness',first)
    return S,first

if __name__=='__main__':
    path=Path(__file__).resolve().parents[2]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
    S,w=run(path.read_text().splitlines()[4]);print('core contacts:',[[v for v in range(17) if S[i]>>v&1] for i in w])
