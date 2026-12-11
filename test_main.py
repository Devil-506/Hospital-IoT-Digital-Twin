import unittest
from main import simulate,alerts
class TestTelemetry(unittest.TestCase):
    def test_normal(self): self.assertEqual(alerts(simulate(1)),[])
    def test_fault(self): self.assertIn('overtemperature',alerts(simulate(10)))
    def test_repeatable(self): self.assertEqual(simulate(4),simulate(4))
    def test_battery(self): self.assertIn('battery_low',alerts(simulate(400)))
