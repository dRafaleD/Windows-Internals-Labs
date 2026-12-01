from lab import intersection, MAX_TICK
import unittest
class Tests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(intersection((100,120),(110,130)),(110,120,10))
    def test_touch(self):
        self.assertEqual(intersection((100,110),(110,120)),(110,110,0))
    def test_disjoint(self):
        self.assertIsNone(intersection((1,2),(3,4)))
    def test_large(self):
        self.assertEqual(intersection((MAX_TICK-1,MAX_TICK),(MAX_TICK,MAX_TICK)),(MAX_TICK,MAX_TICK,0))
    def test_invalid(self):
        with self.assertRaises(ValueError): intersection((2,1),(1,3))
if __name__ == "__main__":
    unittest.main()
