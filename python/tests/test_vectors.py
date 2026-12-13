"""Runs tests/vectors.json against the Python library: python3 -m unittest discover -s python/tests"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "python"))
import dubai_property_rules as dpr  # noqa: E402

VECTORS = json.load(open(os.path.join(ROOT, "tests", "vectors.json"), encoding="utf-8"))


class Vectors(unittest.TestCase):
    def test_vectors(self):
        for i, case in enumerate(VECTORS["cases"]):
            kwargs = dict(case.get("kwargs", {}))
            kwargs.setdefault("on", VECTORS["on"])
            with self.subTest(i=i, fn=case["fn"], args=case["args"], kwargs=kwargs):
                got = getattr(dpr, case["fn"])(*case["args"], **kwargs)
                want = case["expect"]
                if isinstance(want, dict):
                    for k, v in want.items():
                        self.assertEqual(got[k], v, case["why"])
                else:
                    self.assertEqual(got, want, case["why"])

    def test_lines_add_up(self):
        r = dpr.purchase_costs(1500000, loan=1200000, on=VECTORS["on"])
        self.assertEqual(round(sum(l["amount"] for l in r["lines"]), 2), r["total"])

    def test_every_rule_has_a_live_source_record(self):
        for r in dpr.data["rules"]:
            for s in r["sources"]:
                self.assertTrue(dpr.source(s["id"])["url"].startswith("https://"))

    def test_rule_versions(self):
        self.assertEqual(dpr.rule("cbuae.ltv", "2019-01-01")["effective_to"], "2020-04-07")
        self.assertIsNone(dpr.rule("cbuae.ltv", "2026-12-13")["effective_to"])
        with self.assertRaises(KeyError):
            dpr.rule("cbuae.ltv", "2012-01-01")


if __name__ == "__main__":
    unittest.main()
