import unittest
from dataclasses import replace
from main import simulate,alerts

class TelemetryContract(unittest.TestCase):
    def test_invalid_sequence(self):
        for seq in (-1,True,1.5):
            with self.assertRaises(ValueError):simulate(seq)
    def test_invalid_readings(self):
        reading=simulate(0)
        for changes in ({'temperature':float('nan')},{'battery':101},{'vibration':-1},{'vibration':True},{'battery':float('inf')}):
            with self.assertRaises(ValueError):alerts(replace(reading,**changes))
    def test_faults(self):
        self.assertEqual(alerts(simulate(0)),[])
        self.assertIn('vibration',alerts(simulate(9)))
        self.assertIn('overtemperature',alerts(simulate(9)))
