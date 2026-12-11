import unittest
from incidence_round_trip import check_round_trip


class Contract(unittest.TestCase):
    def setUp(self):
        self.w = 'w'
        self.start = (self.w, frozenset({('w','u','+'), ('u','w','+')}))
        self.new = ('w','v','-')

    def run_pair(self, f, r):
        return check_round_trip(self.start,self.w,f,r,lambda state,key: state)

    def test_extension_returns_twice(self):
        self.assertEqual(self.run_pair(lambda s:(s[0],s[1]|{self.new}),
                                       lambda s:(s[0],s[1]-{self.new})),self.start)

    def test_replaced_witness_on_forward(self):
        with self.assertRaisesRegex(AssertionError,'witness changed'):
            self.run_pair(lambda s:('substitute',s[1]),lambda s:self.start)

    def test_missing_converse_at_return(self):
        with self.assertRaisesRegex(AssertionError,'missing'):
            self.run_pair(lambda s:s,lambda s:(s[0],s[1]-{('u','w','+')}))

    def test_changed_old_sign_at_intermediate(self):
        f=lambda s:(s[0],(s[1]-{('w','u','+')})|{('w','u','-')})
        with self.assertRaisesRegex(AssertionError,'original scope'):
            check_round_trip(self.start,self.w,f,lambda s:self.start,lambda s,key:s,
                             in_original_scope=lambda r:r[:2] in [('w','u'),('u','w')])

    def test_second_intermediate_changes_new_sign_only(self):
        signs=iter('+-')
        f=lambda s:(s[0],s[1]|{('w','v',next(signs))})
        with self.assertRaisesRegex(AssertionError,"'intermediate', 2"):
            check_round_trip(self.start,self.w,f,lambda s:self.start,lambda s,key:s,
                             in_original_scope=lambda r:'v' not in r[:2])

    def test_involution_cannot_cancel_first_bad_return(self):
        with self.assertRaisesRegex(AssertionError,"'return', 1"):
            self.run_pair(lambda s:s,lambda s:(s[0],s[1]^{self.new}))


if __name__=='__main__': unittest.main()
