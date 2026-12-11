"""Pair queries use only the marked seed and its four ordered mirror lines."""
from itertools import combinations
from collections import Counter
from reflected_pair_evidence import DEFAULT, SEED as V, words


def run(p,w):
    for i in w:p=DEFAULT.hinges[i].reflect(p)
    return p


def depth_one(p):return p in DEFAULT.live


def admissible(w):
    return all(depth_one(run(p,w[:j])) for j in range(2,len(w)+1) for p in V[:2])


def read(u,v,ws):
    # Explicit legacy color projection. Caller selects words (including rejected
    # words in the ungated control); preserve paths in DEFAULT for other readers.
    allowed=set(ws)
    right={h.word:h for h in DEFAULT.histories(v,admitted_only=False)}
    result={abs(h.source-right[h.word].source) in (1,4)
            for h in DEFAULT.histories(u,admitted_only=False) if h.word in allowed and h.word in right}
    # Preserve the old inverse-query API for experimental words outside grow().
    for w in allowed-set(words()):
        a,b=run(u,w[::-1]),run(v,w[::-1])
        if a in V and b in V:result.add(abs(V.index(a)-V.index(b)) in (1,4))
    return result


if __name__=='__main__':
    from check_mark_length_completion import setup,Solver
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    c=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];c.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=c) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    for label,ws in [('one',[w for w in words() if len(w)<=1]),('ordered',list(words())),('prefix',[w for w in words() if admissible(w)])]:
        counts=Counter();wrong=[]
        for e,i in ids.items():
            result=read(*e,ws);assert result==read(*e[::-1],ws)
            state='absent' if not result else 'conflict' if len(result)>1 else 'correct' if (i in model) in result else 'wrong'
            counts[state]+=1
            if state in ('wrong','conflict'):wrong.append(e)
        print(label,ws,counts,wrong[:1])
        for e in [((1,3),(2,1)),((1,3),(2,3))]:print(e,[(w,[run(x,w[::-1]) for x in e]) for w in ws if read(*e,[w])])
    lens=lambda a,b:sum((x-y)**2 for x,y in zip(a,b));ds={lens(*e) for e in combinations(V,2)};print('seed squared lengths',ds,'excluded',sum(lens(*e) not in ds for e in ids))
