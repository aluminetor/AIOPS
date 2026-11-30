import unittest
from labs.tickets import classify
from labs.monitoring import generate
from labs.kpis import calculate

class LabTests(unittest.TestCase):
    def test_triage(self):
        self.assertEqual(classify("Sin internet")["priority"], "P1")
        self.assertEqual(classify("SIN INTERNET")["priority"], "P1")
        self.assertEqual(classify("Alta latencia")["priority"], "P2")
        self.assertEqual(classify("Problema wifi")["category"], "WiFi")
        self.assertEqual(classify("Otro")["category"], "Revisión manual")

    def test_telemetry(self):
        rows = list(generate())
        self.assertEqual(len(rows), 672)
        self.assertEqual(sum(r["injected_anomaly"] for r in rows), 17)
        self.assertTrue(all(0 <= r["loss_pct"] <= 100 for r in rows))
        self.assertTrue(all(r["latency_ms"] >= 0 for r in rows))

    def test_kpis(self):
        a, b = calculate()
        self.assertEqual(a[:4], ("A", 2, 45.0, 0))
        self.assertEqual(b[:4], ("B", 2, 15.0, 1))
        self.assertAlmostEqual(a[4], 100 * 1410 / 1440)

if __name__ == "__main__":
    unittest.main()
