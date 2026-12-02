import unittest
from lab import review_intervals, MAX_TICK

class Tests(unittest.TestCase):
    def test_three(self):
        self.assertEqual(review_intervals([("a",100,130),("b",110,140),("c",115,120)]),
            {"status":"consistent","intersection":(115,120),"sources":["a","b","c"]})
    def test_touch(self):
        self.assertEqual(review_intervals([("a",1,2),("b",2,3)])["intersection"],(2,2))
    def test_conflict(self):
        result=review_intervals([("a",1,2),("b",3,4)])
        self.assertEqual(result,{"status":"conflict","intersection":None,"sources":["a","b"]})
    def test_missing(self):
        self.assertEqual(review_intervals([])["status"],"missing")
    def test_duplicate(self):
        with self.assertRaises(ValueError): review_intervals([("a",1,2),("a",1,3)])
    def test_range(self):
        with self.assertRaises(ValueError): review_intervals([("a",0,MAX_TICK+1)])

if __name__ == "__main__":
    unittest.main()
