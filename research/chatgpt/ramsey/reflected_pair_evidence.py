"""Exact construction evidence, BEFORE any graph or color projection.
Scope: the marked pentagon and contiguous ordered reflection words used by grow().
Hinges are numbered 0..3 in forward growth order (QR, RS, SA, AP).
"""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from check_meet_project_step import join, foot

SEED = ((-1, 0), (1, 0), (1, 1), (0, 2), (-1, 2))


def words():
    yield ()
    for i in range(4):
        for end in range(i + 1, 5):
            yield tuple(range(i, end))


@dataclass(frozen=True)
class Hinge:
    start: tuple
    end: tuple

    @property
    def line(self):
        return join(self.start, self.end)

    def parameter(self, p):
        """Parameter of the foot on the oriented line. Finite side iff 0 <= t <= 1."""
        dx, dy = (b-a for a, b in zip(self.start, self.end))
        return Fraction((p[0]-self.start[0])*dx + (p[1]-self.start[1])*dy, dx*dx + dy*dy)

    def reflect(self, p):
        return tuple(2*f-x for f, x in zip(foot(p, self.line), p))


@dataclass(frozen=True)
class History:
    source: int
    word: tuple
    points: tuple              # Includes the source and every prefix, even fixed steps.
    marks: tuple               # Ordered (root, tip) at each prefix.
    mark_live: tuple           # Separate status for each end, at each prefix.

    @property
    def admitted(self):
        return all(a and b for a, b in self.mark_live)


@dataclass(frozen=True)
class PairEvidence:
    sites: tuple               # Canonical endpoint order; does not reorder any history.
    roles: tuple               # All admitted endpoint histories, not one per site.

    def common(self):
        return tuple((a,b) for a,b in product(*self.roles) if a.word == b.word)


class Construction:
    def __init__(self, seed=SEED):
        self.seed = tuple(seed)
        if len(self.seed) != 5 or len(set(self.seed)) != 5:
            raise ValueError('need five distinct seed sites in marked cycle order')
        self.hinges = tuple(Hinge(self.seed[k], self.seed[(k+1)%5]) for k in range(1,5))
        self.live = frozenset(self.seed).union(h.reflect(p) for h in self.hinges for p in self.seed)
        self.by_site = {}
        for w in words():
            paths = [(p,) for p in self.seed]
            for k in w:
                paths = [path + (self.hinges[k].reflect(path[-1]),) for path in paths]
            marks = tuple(zip(paths[0], paths[1]))
            status = tuple((p in self.live, q in self.live) for p,q in marks)
            for i,path in enumerate(paths):
                h = History(i,w,path,marks,status)
                self.by_site.setdefault(path[-1],[]).append(h)

    def histories(self, p, *, admitted_only=True):
        return tuple(h for h in self.by_site.get(p,()) if not admitted_only or h.admitted)

    def pair(self, u, v):
        if u == v or not {u,v} <= self.live:
            raise ValueError('need two distinct live sites')
        sites = tuple(sorted((u,v)))
        return PairEvidence(sites,tuple(self.histories(p) for p in sites))

    def primary_role(self, p):
        """Legacy projection: identity first, then earliest single reflection (1-based)."""
        hs = (h for h in self.histories(p) if len(h.word)<=1)
        h = min(hs,key=lambda h:(len(h.word),h.word,h.source))
        return h.source, (1+h.word[0] if h.word else 0)


DEFAULT = Construction()
