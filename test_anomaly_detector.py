import unittest
from anomaly_detector import score_transactions

def txn(ts, amt=1000, device="phone-1", payee="rent", city="Dhaka", acct="A1"):
    return {"timestamp": ts, "account": acct, "amount": amt,
            "device": device, "payee": payee, "city": city}

BASE = [txn(f"2026-12-{d:02d}T10:00:00") for d in range(1, 8)]

class TestDetector(unittest.TestCase):
    def test_normal_is_low(self):
        r = score_transactions(BASE + [txn("2026-12-08T10:00:00")])
        self.assertEqual(r[-1]["level"], "LOW")

    def test_takeover_pattern_high(self):
        r = score_transactions(BASE + [txn("2026-12-08T03:00:00", amt=400000,
                                           device="unknown", payee="mule", city="Chattogram")])
        self.assertEqual(r[-1]["level"], "HIGH")
        self.assertIn("new device", r[-1]["reasons"])

    def test_velocity(self):
        burst = [txn(f"2026-12-08T10:{m:02d}:00", amt=9000, payee="x") for m in (0, 10, 20, 30)]
        r = score_transactions(BASE + burst)
        self.assertTrue(any("txns in 1h" in ";".join(t["reasons"]) for t in r))

    def test_first_txn_not_flagged_for_newness(self):
        r = score_transactions([txn("2026-12-01T10:00:00")])
        self.assertEqual(r[0]["score"], 0)

if __name__ == "__main__":
    unittest.main()
