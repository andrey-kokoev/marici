"""All labelled one-element extensions from empty, for [3,4]. No starting
witness, isomorphism catalogue, target order, or stopping bound is input.
Old colours stay fixed. Rows are red-neighbour bit masks. New labels follow
insertion order. Compute attainable order from children, not vice versa.
"""
from collections import Counter, defaultdict


def derive():
    counts=Counter(); stop=Counter(); bests=defaultdict(Counter); examples={};terminal={};growth={}
    def visit(rows,ind,triples,trace):
        n=len(rows);counts[n]+=1;best=n;children=0
        for s in ind:
            if any(not (s&t) for t in triples):continue
            children+=1;v=1<<n
            beyond=[a|v for a in ind if not(a&s)]
            newrows=tuple(r|(v if s>>i&1 else 0) for i,r in enumerate(rows))+(s,)
            top=visit(newrows,ind+beyond,triples+[a for a in beyond if a.bit_count()==3],trace+(s,))
            best=max(top,best)
        if not children:
            stop[n]+=1
            if n not in terminal or trace<terminal[n]:terminal[n]=trace
        bests[n][best]+=1
        if (n,best) not in examples or trace<examples[n,best]:examples[n,best]=trace
        if n<=5:growth[trace]=(children,best)
        return best
    maximum=visit((),[0],[],())
    for n in sorted(counts):print(n,counts[n],stop[n],bests[n][maximum],dict(sorted(bests[n].items())))
    print('maximum',maximum)
    for n in sorted(counts):
        missed=[b for b in bests[n] if b<maximum]
        if missed:
            tr=examples[n,min(missed)];print('earliest loss trace',tr,'sibling continuations',sorted((t[-1],v) for t,v in growth.items() if t[:-1]==tr[:-1] and len(t)==len(tr)));break
    n=min(stop);print('earliest terminal',n,terminal[n])
    return maximum

if __name__=='__main__':derive()
