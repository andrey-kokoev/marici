"""Field-search witnesses. Store full label assignments, not just seed charts or counts.
Coordinates are exact rationals; the JSONL format is an optional audit artifact.
"""
from dataclasses import dataclass
from fractions import Fraction
import argparse
import json


@dataclass(frozen=True)
class Witness:
    stage: str
    candidate: tuple | None
    labels: tuple
    failures: tuple

    def record(self):
        point=lambda p:[str(Fraction(x)) for x in p]
        return {'stage':self.stage,'candidate':None if self.candidate is None else point(self.candidate),
                'labels':[[point(p),n] for p,n in self.labels],
                'failed_relations':[[point(u),point(v),red] for u,v,red in self.failures]}


class Evidence:
    def __init__(self):
        self.witnesses=set()

    def add(self,stage,candidate,m,failures=()):
        w=Witness(stage,candidate,tuple(sorted(m.items())),tuple(sorted(failures)))
        self.witnesses.add(w)
        return w

    def dump(self,path):
        with open(path,'w',encoding='utf-8') as out:
            for line in sorted(json.dumps(w.record(),sort_keys=True) for w in self.witnesses):
                print(line,file=out)


def cli(audit):
    parser=argparse.ArgumentParser();parser.add_argument('--evidence',metavar='PATH',help='write full assignments as JSONL');args=parser.parse_args()
    evidence=audit()
    if args.evidence:evidence.dump(args.evidence)
