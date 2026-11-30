import unittest
from lab import intersect

class IntervalTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(intersect([("a",100,120),("b",110,130)]),("consistent",(110,120)))
    def test_touching(self):
        self.assertEqual(intersect([("a",100,110),("b",110,120)]),("consistent",(110,110)))
    def test_disjoint(self):
        self.assertEqual(intersect([("a",100,110),("b",111,120)]),("conflict",None))
    def test_missing(self):
        self.assertEqual(intersect([]),("missing",None))
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            intersect([("a",100,110),("a",100,110)])

if __name__ == "__main__":
    unittest.main()
