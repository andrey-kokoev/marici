"""Regression tests for occurrence retention, independent of graph completion."""
import unittest
from itertools import combinations
from reflected_pair_evidence import DEFAULT as g, words
from check_isolated_ordered_pullback import read
from check_cga_isolated_root import axes,flip,shape


class EvidenceTests(unittest.TestCase):
    def test_all_paths(self):
        traces={}
        for w in words():
            paths=[]
            for p in shape:
                path=[p]
                for k in w:path.append(flip(path[-1],axes[k]))
                paths.append(tuple(path))
            marks=tuple(zip(paths[0],paths[1]))
            for i,path in enumerate(paths):
                traces[i,w]=path
                h,=[h for h in g.histories(path[-1],admitted_only=False) if (h.source,h.word)==(i,w)]
                self.assertEqual((h.points,h.marks),(path,marks));self.assertEqual(h.mark_live,tuple((p in g.live,q in g.live) for p,q in marks))
        self.assertEqual(sum(map(len,g.by_site.values())),len(traces))

    def test_all_pairs(self):
        counts=[0,0];self.assertEqual(len(g.live),17)
        for u,v in combinations(sorted(g.live),2):
            e=g.pair(u,v);self.assertEqual(e,g.pair(v,u));self.assertEqual(e.roles,(g.histories(u),g.histories(v)))
            colors={abs(a.source-b.source) in (1,4) for a,b in e.common()}
            for k,ws in enumerate(([w for w in words() if len(w)<=1],{h.word for hs in e.roles for h in hs})):
                result=read(u,v,ws);counts[k]+=bool(result)
                if k:self.assertEqual(colors,result)
        self.assertEqual(counts,[46,48])

    def test_relation_reasons(self):
        from reflected_relation_evidence import Reason,reasons,consistent_color
        rs=reasons(*shape[:2]);self.assertEqual({r.rule for r in rs},{'mark length','root row','common word'})
        with self.assertRaises(ValueError):consistent_color(rs+(Reason('negative control',False),))
        for u,v in combinations(sorted(g.live),2):
            rs=reasons(u,v);self.assertEqual(rs,reasons(v,u));consistent_color(rs)

    def test_hinge_and_projection(self):
        a=shape[-1];self.assertTrue({(),(2,),(3,)}<={h.word for h in g.histories(a) if h.points[0]==a})
        hinge=g.hinges[2];self.assertEqual(hinge.parameter(shape[0]),1);self.assertLess(hinge.parameter(shape[1]),0)
        with self.assertRaises(ValueError):g.pair(a,a)

if __name__=='__main__':unittest.main()
