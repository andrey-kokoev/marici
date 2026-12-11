"""Keep independent reasons for a partial relation. No graph/completion input."""
from dataclasses import dataclass
from reflected_pair_evidence import DEFAULT, History
from check_cga_isolated_root import canonical

@dataclass(frozen=True)
class Reason:
    rule: str
    red: bool
    paths: tuple[History, ...] = ()


def reasons(u,v):
    pair=DEFAULT.pair(u,v);u,v=pair.sites
    result=[Reason('common word',abs(a.source-b.source) in (1,4),(a,b)) for a,b in pair.common()]
    p,q=DEFAULT.seed[:2]
    norm=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))
    if norm(u,v)==norm(p,q):result.append(Reason('mark length',True))
    if p in pair.sites:result.append(Reason('root row',canonical(v if p==u else u)))
    return tuple(result)


def consistent_color(rs):
    values={r.red for r in rs}
    if len(values)>1:raise ValueError(f'conflicting relation evidence: {rs!r}')
    return next(iter(values),None)
