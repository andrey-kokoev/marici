import json
import unittest
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from reflected_field_evidence import Evidence
from check_direct_qr_center import audit as qr
from check_center_first_extension import audit as extend
from check_two_mirror_center_patch import red


class FieldEvidenceTests(unittest.TestCase):
    def test_snapshot_and_export(self):
        e=Evidence();p=(F(1,3),0);m={p:3};e.add('a',None,m);m[p]=4;e.add('a',None,m)
        with TemporaryDirectory() as d:
            f=Path(d)/'audit.jsonl';e.dump(f);first=f.read_bytes();e.dump(f);self.assertEqual(first,f.read_bytes())
            rows=[json.loads(line) for line in first.splitlines()]
            self.assertEqual([r['labels'] for r in rows],[[[['1/3','0'],n]] for n in [3,4]])

    def test_center_and_extensions(self):
        with redirect_stdout(StringIO()):base=qr();extension=extend()
        for e in (base,extension):
            for w in e.witnesses:
                m=dict(w.labels);self.assertEqual(m[w.candidate],0)
                self.assertEqual(len(set(m.values())),len(m))
                for u,v,b in w.failures:self.assertNotEqual(red(m[u],m[v]),b)
        fits=[w for w in base.witnesses if not w.failures];self.assertEqual(len(fits),10);self.assertEqual({w.candidate for w in fits},{(-1,4)})
        trials=[w for w in extension.witnesses if w.stage=='one-site extension' and (2,2) in dict(w.labels)]
        self.assertEqual(len(trials),12);self.assertEqual([(w.candidate,dict(w.labels)[(2,2)]) for w in trials if not w.failures],[((-1,4),7)])

if __name__=='__main__':unittest.main()
