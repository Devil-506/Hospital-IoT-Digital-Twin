import unittest
from validation import evaluate
class TestReplay(unittest.TestCase):
    def test_injected_faults(self):
        r=evaluate();self.assertEqual(r['simulated_readings'],1440)
        self.assertEqual(r['injected_fault_samples'],360)
        self.assertEqual(r['missed_injected_faults'],0)
        self.assertEqual(r['false_fault_samples'],0)
        self.assertGreater(r['alerts_by_type']['battery_low'],0)
