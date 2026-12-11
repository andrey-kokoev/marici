"""7 is a partial fill; check both partial writes and their inverses twice.
Fresh IDs T and U denote tail-contact and non-tail-contact slots, not order."""
from itertools import product
from collections import defaultdict
from ramsey_relational_extensions import next_states


def audit():
    V=set(range(5));o='centre';base={v:{(v-1)%5,(v+1)%5} for v in V};base[o]=set()
    for a,d in product(V,(-1,1)):
        m=a,(a+d)%5;h=m[1];n,=base[h]-{a};b,=base[n]-{h};w,=base[a]&base[b];s={a:b,b:a,h:n,n:h,w:w,o:o}
        im=lambda r:frozenset(s[i] for i in r)
        def completions(part,first,last,mode):
            for g,_ in next_states(part,m,last,(3,4)):
                A,B=g[first],g[last]
                if first in B:continue
                if {im(A),im(B)}!={A,B}:continue
                if (im(A)==A)!=(mode=='fixed'):continue
                if (a in B)!=(last=='T'):continue
                yield g
        finals=defaultdict(list)
        for mode,first in product(('fixed','exchange'),('T','U')):
            last='U' if first=='T' else 'T';start=base;trace=[]
            for repeat in range(2):
                opts=[g for g,_ in next_states(start,m,first,(3,4)) if (a in g[first])==(first=='T') and any(completions(g,first,last,mode))];part,=opts
                end,=completions(part,first,last,mode)
                # Reverse uses only live links, mark, centre tag, and schedule.
                gone,=[z for z in end[o] if (z in end[a])==(last=='T')]
                drop=lambda G,z:{v:r-{z} for v,r in G.items() if v!=z}
                back=drop(end,gone);assert back==part
                gone,=back[o];start=drop(back,gone);assert start==base
                trace.append((part,end))
            assert trace[0]==trace[1];finals[mode].append(trace[0][1]);
        for ends in finals.values():assert ends[0]==ends[1]
        F=finals['fixed'][0];E=finals['exchange'][0]
        assert F!=E and F['T']=={o,a,b} and F['U']=={o,w} and E['T']=={o,a,n} and E['U']=={o,h,b}
    print('10 marks x 2 fills x 2 schedules: both complete round trips exact')

if __name__=='__main__':audit()
