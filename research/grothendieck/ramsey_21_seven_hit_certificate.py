"""Certify failure of a single next stay by minimal independent hitting sets, not graph search."""
import gzip
from pathlib import Path
from ramsey_bound_five_count import decode

ROWS = (303760, 528651, 1313952, 589895, 671818, 1048871, 21578)
RECORD = 'T@oWM_JSc@sOISSBSeBCOCHCCBNC?GIWCG@p'


def advance(g, states, t):
    candidates=set()
    for s in states:
        if s&t:
            candidates.add(s)
        else:
            left=t
            while left:
                bit=left&-left; left-=bit
                if not (g[bit.bit_length()-1]&s): candidates.add(s|bit)
    mins=[]
    for x in sorted(candidates,key=lambda a:(a.bit_count(),a)):
        if not any(y&x==y for y in mins): mins.append(x)
    return mins


def finish(g, rows):
    states=[0];sizes=[]
    for t in rows:
        states=advance(g,states,t);sizes.append(len(states))
    return states,sizes


def main():
    path=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/r37_21.g6.gz'
    with gzip.open(path,'rt') as f:assert next(f).strip()==RECORD
    g=decode(RECORD)
    for t in ROWS:
        assert t.bit_count()==6 and all(not (g[i]&t) for i in range(21) if t>>i&1)
    states,sizes=finish(g,ROWS);assert not states;print('minimal independent hitting sets after each test:',sizes)
    for i,t in enumerate(ROWS):
        survivors,_=finish(g,ROWS[:i]+ROWS[i+1:]);s=survivors[0]
        assert not(s&t) and all(s&r for r in ROWS if r!=t)
        print('omit',i+1,'witness',s)


if __name__=='__main__':main()
