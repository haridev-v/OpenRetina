import json
import unittest
from pathlib import Path
from analysis.solvers.linear_torsion import evaluate

class TorsionTest(unittest.TestCase):
    def test_shared_cases(self):
        p = Path(__file__).resolve().parents[1] / "analysis/benchmarks/two-implementations.record.json"
        for c in json.loads(p.read_text())["extensions"]["cases"]:
            self.assertEqual(evaluate(c["theta"], c["theta0"], c["k"]), (c["torque"], c["energy"]))
    def test_signed(self):
        self.assertEqual(evaluate(0, .5, 2), (-1, .25))
    def test_rest(self):
        self.assertEqual(evaluate(.5, .5, 2), (0, 0))
    def test_invalid(self):
        for args in [(0, 0, -1), (float("nan"), 0, 1)]:
            with self.assertRaises(ValueError):
                evaluate(*args)
