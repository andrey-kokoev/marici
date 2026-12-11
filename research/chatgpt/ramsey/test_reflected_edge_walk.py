import unittest
from reflected_edge_walk import Walk,leg
from check_reflected_path_boundary import comparisons

class WalkTests(unittest.TestCase):
    def test_each_hinge_has_two_owners(self):
        for k in range(4):
            side=(k+1,(k+2)%5)
            a,b=[Walk(leg(w,side)) for w in [(),(k,)]]
            loop=a.compare(b)
            self.assertNotEqual(a,b);self.assertEqual(loop.chain(glue_hinges=True),{})
            self.assertEqual(len(loop.chain(glue_hinges=False)),2)
            self.assertEqual(loop.steps,(a.steps[0],b.steps[0].reverse()))

    def test_witness_paths(self):
        loops=[]
        for a,b in comparisons():
            loop=a.compare(b);loops.append(loop)
            self.assertEqual(loop.steps[:len(a.steps)],a.steps)
            self.assertEqual(loop.steps[len(a.steps):],b.reverse().steps)
            self.assertEqual(loop.reverse().reverse(),loop)
            self.assertEqual(tuple(s.word for s in a.steps if s.word),tuple(s.word for s in b.steps if s.word))
        self.assertEqual([len(w.steps) for w in loops],[11,13]);self.assertNotEqual(*loops)
        self.assertEqual(*(w.chain(glue_hinges=True) for w in loops))

    def test_invalid_joins(self):
        with self.assertRaises(ValueError):leg((),(0,2))
        with self.assertRaises(ValueError):Walk(leg((),(0,1))+leg((),(3,4)))
        with self.assertRaises(ValueError):Walk(leg((),(0,1))).compare(Walk(leg((),(0,4))))

if __name__=='__main__':unittest.main()
