import unittest
from tools.shutter_trace import analyze

class TraceTest(unittest.TestCase):
    def test_trapezoid(self):
        # 1 ms ramps, 8 ms plateau -> 9 ms effective, 9.9 ms at 5%
        p=[(-.001,0),(0,0),(.001,1),(.009,1),(.010,0),(.011,0)]
        r=analyze(p,0,1)
        self.assertAlmostEqual(r['effective_time_ms'],9)
        self.assertAlmostEqual(r['threshold_width_ms'],9.9)
    def test_calibration(self):
        p=[(0,.1),(.001,1.1),(.002,.1)]
        self.assertAlmostEqual(analyze(p,.1,1.1)['effective_time_ms'],1)
    def test_reject_unsorted(self):
        with self.assertRaises(ValueError): analyze([(0,0),(0,1),(1,0)],0,1)
    def test_reject_truncated(self):
        with self.assertRaises(ValueError): analyze([(0,1),(1,1),(2,0)],0,1)
    def test_reject_multiple(self):
        with self.assertRaises(ValueError): analyze([(0,0),(1,1),(2,0),(3,1),(4,0)],0,1)
    def test_reject_bad_calibration(self):
        with self.assertRaises(ValueError): analyze([(0,0),(1,1),(2,0)],1,1)
    def test_above_reference_flag(self):
        r=analyze([(0,0),(1,1.2),(2,0)],0,1)
        self.assertTrue(any('exceeds' in w for w in r['warnings']))
    def test_nonfinite(self):
        with self.assertRaises(ValueError): analyze([(0,0),(1,float('nan')),(2,0)],0,1)
