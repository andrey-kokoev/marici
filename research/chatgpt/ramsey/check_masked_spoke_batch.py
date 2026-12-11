"""Hide the spoke column 2 of the six rows. Enumerate its 64 fillings;
let the existing writer determine ALL 15 internal links for each filling.
Only the writer decides success. No match to a known internal graph needed."""
from itertools import combinations
from collections import Counter
from check_six_spoke_row_origins import base,rows
from ramsey_batch_links import wire_footprints

def run():
    masked=[r-{2} for r in rows];tab=Counter();single={};survive=[]
    for m in range(64):
        r=[s|({2} if m>>k&1 else set()) for k,s in enumerate(masked)]
        try:g,tr=wire_footprints(base,r,(4,5))
        except ValueError as e:tab['reject',bool(m&32)]+=1;continue
        tab['pass',bool(m&32)]+=1;survive.append(m)
        single[m]=({(i,j) for i,j in combinations(range(16,22),2) if j in g[i]},tr)
    print('counts',tab,'passing masks',survive)
    for m in survive:
        if m>=32:continue
        a,ta=single[m];b,tb=single[m|32];print('paired',m,m|32,'different links',sorted(a^b),'different mechanisms',sorted(ta.forced.keys()^tb.forced.keys()|ta.copies.keys()^tb.copies.keys()))
    other=sum(1<<i for i,r in enumerate(rows[:5]) if 2 in r)
    for m in (other,other|32):
        if m not in single:print('fixed five',m,'reject');continue
        es,t=single[m];print('fixed five',m,'pass',sorted(es),'forced/copied/default',len(t.forced),len(t.copies),len(t.defaults))
if __name__=='__main__':run()
