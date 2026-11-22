"""司祲（SIJIN）算子骨架单测：名帖完整、桩位齐整、只增不覆盖。"""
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

    def test_report_stub(self):
        with self.assertRaises(NotImplementedError):
            self.op.report(None)

    def test_subscribe_stub(self):
        with self.assertRaises(NotImplementedError):
            self.op.subscribe(None)


if __name__ == "__main__":
    unittest.main()
