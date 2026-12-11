"""Edge walks on the seed and single-reflection copies. No color or payload action."""
from collections import Counter
from dataclasses import dataclass
from reflected_pair_evidence import DEFAULT


@dataclass(frozen=True)
class Step:
    word: tuple                 # Empty for seed; (k,) for reflected copy k.
    source: tuple               # Ordered seed-vertex indices, not geometric endpoints.
    start: tuple
    end: tuple

    def reverse(self):
        return Step(self.word, self.source[::-1], self.end, self.start)


def leg(word, indices, construction=DEFAULT):
    """Caller supplies the copy: never guess the owner of a shared hinge edge."""
    if word not in ((), (0,), (1,), (2,), (3,)):
        raise ValueError('expected seed or single-reflection copy')
    indices = tuple(indices)
    if len(indices) < 2 or any(i not in range(5) for i in indices):
        raise ValueError('expected at least two seed indices in 0..4')
    sites = construction.seed
    if word:
        sites = tuple(construction.hinges[word[0]].reflect(p) for p in sites)
    out = []
    for i,j in zip(indices, indices[1:]):
        if (i-j)%5 not in (1,4):
            raise ValueError('step is not a pentagon edge')
        out.append(Step(word,(i,j),sites[i],sites[j]))
    return tuple(out)


@dataclass(frozen=True)
class Walk:
    steps: tuple

    def __post_init__(self):
        if not self.steps or any(a.end != b.start for a,b in zip(self.steps,self.steps[1:])):
            raise ValueError('expected a nonempty connected walk')

    @property
    def endpoints(self):
        return self.steps[0].start, self.steps[-1].end

    def reverse(self):
        return Walk(tuple(s.reverse() for s in reversed(self.steps)))

    def compare(self, other):
        if self.endpoints != other.endpoints:
            raise ValueError('comparison requires equal ordered endpoints')
        return Walk(self.steps + other.reverse().steps)

    def chain(self, *, glue_hinges):
        """Explicit lossy projection. The walk itself remains ordered and unchanged."""
        counts = Counter()
        for s in self.steps:
            u,v = (s.start,s.end) if glue_hinges else s.source
            edge = tuple(sorted((u,v)))
            counts[edge if glue_hinges else (s.word,edge)] += 1 if u<v else -1
        return {e:n for e,n in counts.items() if n}
