"""Reverse the physical motion, not the order of independent trials. Rewind
front time as well as the frame. On return reconsider both proposals at every
tick with the ordinary write-only rule (no visited-set shortcut)."""
from itertools import product
from check_dihedral_span_flags import run


def trial(blocks,phase,n=35):
    word=''.join({'A':'RFRF','B':'FRFR'}[c] for c in blocks)
    full=(1<<n)-1;seed=2|(1<<(n-1));red=seed;sg,b=1,phase;t=0;trace=[]
    def write(red,sg,b,t):
        for h in (1,-1):
            p=(sg*(1+h*3*t)+b)%n;d=min(p,n-p)
            if not d or red>>d&1:continue
            m=red|1<<d|1<<(n-d)
            if all(not(m&(((m<<j)|(m>>(n-j)))&full)) for j in range(1,n//2+1) if m>>j&1):red=m
        return red
    while True:
        trace.append((sg,b));red=write(red,sg,b,t);op=word[t%len(word)]
        if op=='R':b=(b+1)%n
        else:sg,b=-sg,(-b)%n
        t+=1
        if not t%n and not t%len(word) and (sg,b)==(1,phase):break
    forward=red;assert forward==run(n,word,phase)[1]
    for t in reversed(range(len(trace))):
        if word[t%len(word)]=='R':b=(b-1)%n
        else:sg,b=-sg,(-b)%n
        assert (sg,b)==trace[t];red=write(red,sg,b,t)
    return (sg,b)==(1,phase),red==seed,red==forward,forward,len(trace)

if __name__=='__main__':
    counts=[0]*3
    for blocks in map(''.join,product('AB',repeat=4)):
        for phase in range(35):
            frame,matrix,nochange,mask,ticks=trial(blocks,phase)
            for j,val in enumerate((frame,matrix,nochange)):counts[j]+=val
            if blocks=='AABB' and phase==23:print(blocks,phase,ticks,[j for j in range(1,18) if mask>>j&1])
    print('out of 560: frame restored, matrix restored, unchanged since turnaround:',counts)
