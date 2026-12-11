"""First row of the batch, not the full pentagon-to-eight write."""
from dataclasses import dataclass
from incidence_round_trip import check_round_trip
from ramsey_forward_constructor import initial_pair, two_arm_step, shared_square


@dataclass
class State:
    first: dict
    mark: tuple


def forward(s):
    new=max(s.first)+1  # allocation only; reverse does not use the label
    return State({**s.first,new:frozenset()},s.mark)


def reverse(s):
    isolated,=(v for v,row in s.first.items() if not row)
    return State({v:row for v,row in s.first.items() if v!=isolated},s.mark)


def observe(s,_):
    records={(u,v,'first' if v in row else 'second')
             for u,row in s.first.items() for v in s.first if u!=v}
    return s.mark,records


def audit():
    p,_=two_arm_step(initial_pair());mark=(0,1)
    s=State({i:frozenset(row) for i,row in enumerate(p)},mark)
    ref,_,_=shared_square(p,mark);step=forward(s)
    assert step.first=={i:ref[i]&set(range(6)) for i in range(6)}
    original_ids=frozenset(s.first)
    out=check_round_trip(s,mark,forward,reverse,observe,
                         in_original_scope=lambda r:r[0] in original_ids and r[1] in original_ids)
    assert out==s
    print('two returns passed; mark',mark,'; ordered incidences: 20 -> 30 -> 20 -> 30 -> 20')

if __name__=='__main__':audit()
