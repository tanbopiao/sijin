"""祲霁（SIJIN）算子单测：名帖完整、行为达标、只增不覆盖。"""
import unittest

from sijin import Sijin


class TestSijin(unittest.TestCase):
    def setUp(self):
        self.op = Sijin()

    def test_describe(self):
        d = self.op.describe()
        self.assertEqual(d["repo"], "sijin")
        self.assertEqual(d["code"], "SIJIN")
        self.assertTrue(d["anchor"].startswith("Ω₀⊂⊙∞⊂Ω"))
        self.assertTrue(d["mingwen"])

    def test_report_subscribe(self):
        seen = []
        sid = self.op.subscribe(seen.append)
        out = self.op.report("水位越阈")
        self.assertEqual(out["delivered"], [sid])
        self.assertEqual(seen, ["水位越阈"])
        with self.assertRaises(ValueError):
            self.op.subscribe("非 callable")


if __name__ == "__main__":
    unittest.main()
