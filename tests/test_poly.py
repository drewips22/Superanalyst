import unittest

from poly.demo import sample
from poly.model import audit, forecast, grade


class PolyTest(unittest.TestCase):
    def test_rank(self):
        f = forecast(sample())
        self.assertEqual(len(f["combos"]), 9)
        a, b, c = f["combos"][:3]
        self.assertEqual(a["matches"], ["A", "B"])
        self.assertGreater(a["probability"], b["probability"])
        self.assertGreater(b["probability"], c["probability"])
        self.assertAlmostEqual(a["ev"], a["probability"] / .4 - 1)
        self.assertIsNone(b["ev"])

    def test_missing(self):
        x = sample()
        x["fixtures"][-1]["home"]["matches"][0]["xg_for"] = None
        self.assertIn("D", forecast(x)["excluded"])

    def test_cutoff(self):
        x = sample()
        x["fixtures"][0]["kickoff"] = x["as_of"]
        with self.assertRaises(ValueError):
            forecast(x)

    def test_duplicate(self):
        x = sample()
        x["fixtures"].append(x["fixtures"][0])
        with self.assertRaises(ValueError):
            forecast(x)

    def test_grade(self):
        f = forecast(sample())
        self.assertEqual([r["hit"] for r in grade(f, {"A": 3})["scores"][:3]],
                         [None, False, False])
        self.assertTrue(grade(f, {"A": 3, "B": 4})["scores"][0]["hit"])
        f["combos"][0]["probability"] = 1
        with self.assertRaises(ValueError):
            grade(f, {})

    def test_hold(self):
        f = forecast(sample())
        rows = grade(f, {"A": 3})["scores"]
        self.assertEqual(rows[0]["hold_if_remaining_pregame"], f["games"]["B"]["over"]["2.5"])
        self.assertIsNone(rows[1]["hold_if_remaining_pregame"])
        with self.assertRaises(ValueError):
            grade(f, {"typo": 3})

    def test_sale(self):
        row = {"Combo ID": "x", "Hasil prediksi": "Salah", "Beli USDC": "2",
               "Jual USDC": "3", "Redeem USDC": "0"}
        report = audit([row])
        self.assertEqual((report["correct"], report["profitable"]), (0, 1))
        with self.assertRaises(ValueError):
            audit([row, row])
