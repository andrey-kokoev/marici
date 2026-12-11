"""Local degree proof and a separate six-test certificate on the same fixed parent."""
from ramsey_21_seven_hit_certificate import RECORD, decode, finish

SIX = (150672, 566017, 21578, 1049381, 74388, 285704)


def main():
    g=decode(RECORD); cap=6
    live=[i for i,row in enumerate(g) if row.bit_count()<cap]
    stars=[i for i,row in enumerate(g) if row.bit_count()==cap and
           all(g[j].bit_count()==cap for j in range(len(g)) if row>>j&1)]
    assert live==[12,16,17,20] and stars==[0,1,6,10]
    assert all(not (g[i]&g[j]) for i in range(len(g)) for j in range(i) if g[i]>>j&1)
    print('available attachment sites',live,'saturated star centers',stars)
    print('center 0 neighbors',[i for i in range(len(g)) if g[0]>>i&1])
    for t in SIX:
        assert t.bit_count()==cap and all(not(t&g[i]) for i in range(len(g)) if t>>i&1)
    states,counts=finish(g,SIX);assert not states
    assert all(finish(g,SIX[:i]+SIX[i+1:])[0] for i in range(len(SIX)))
    print('six-test certificate: minimal supports',counts)


if __name__=='__main__':main()
