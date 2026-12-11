"""For each catalogue continuation, delete each possible last vertex and
try the existing preparation writer on the remaining induced 17. Check the
actual deleted contacts, not just legality of the new output."""
from check_batch_a_next_rows import g, legal, templates,V
from check_pivot_preparation import marks,prepare
from collections import Counter
from ramsey_batch_links import wire_footprints

def check():
    bins=Counter();hits=[];failures=Counter();splits=Counter();replays=Counter()
    for r in sorted(legal):
        bad=tuple(sorted(a for a,(_,p) in templates.items() if not any(r>>i&1 for i in a) and len({r>>i&1 for i in p})>1))
        if r>>11&1:splits[bad]+=1
        h=[set(s) for s in g]+[{i for i in V if r>>i&1}];
        for i in h[-1]:h[i].add(17)
        # Peel the tail as a batch. Give the internal writer only its old contacts.
        for start in (14,15,16):
            old=set(range(start));src=[s&old for s in h[:start]];contacts=[s&old for s in h[start:]]
            try:rebuilt,trace=wire_footprints(src,contacts,(4,5));result='exact' if rebuilt==h else 'different'
            except ValueError:result='rejected'
            replays[start,bool(r>>11&1),result]+=1
            if start==14 and result=='different':
                diff={e for e in trace.defaults if e[1] in h[e[0]]};assert all(((j in h[i])!=(j in rebuilt[i]))==((i,j) in diff) for i in range(18) for j in range(i+1,18))
                same=[s for s in legal if (s^r)&((1<<14)-1)==0];print('old contacts',sorted(contacts[-1]),'missed first links',sorted(diff),'catalogue rows with same contacts',len(same))
                # Retain each single batch vertex in turn and relabel it as old.
                for keep in range(14,18):
                    order=list(range(14))+[keep]+[u for u in range(14,18) if u!=keep];target=[{j for j,v in enumerate(order) if v in h[u]} for u in order];base=set(range(15));out,t=wire_footprints([s&base for s in target[:15]],[s&base for s in target[15:]],(4,5));print('retain',keep,'exact',out==target,'new copy links',[(order[i],order[j]) for i,j in t.copies])
        for last in range(18):
            old=[i for i in range(18) if i!=last];src=[{j for j,v in enumerate(old) if v in h[u]} for u in old];found=list(marks(src))
            bins[len(found)]+=1
            if len(found)!=1:continue
            try:m,row,_=prepare(src)
            except (ValueError,AssertionError) as e:failures[type(e).__name__]+=1;continue
            if {old[j] for j in row}==h[last]:hits.append((r,last,m.kind,old[m.source]))
    print('tail replays',sorted(replays.items()));print('meet 11: failed anchor sets',splits);print('preparation mark counts',bins,'failed writes',failures,'exact returns',hits)
if __name__=='__main__':check()
