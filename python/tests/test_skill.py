"""The agent skill's script answers from the same records as the library and cites them."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPT = os.path.join(ROOT, "skills", "dubai-property-costs", "scripts", "rules.py")


def run(*args):
    out = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


class SkillScript(unittest.TestCase):
    def test_purchase_total_and_sources(self):
        d = run("--on", "2026-12-13", "purchase", "--price", "1500000", "--loan", "1200000")
        self.assertEqual(d["result"]["total"], 67990.0)
        ids = [r["rule"] for r in d["rules"]]
        self.assertIn("dld.transfer_fee", ids)
        self.assertIn("uae.vat_rate", ids)
        for r in d["rules"]:
            self.assertTrue(r["sources"], r["rule"])
            for s in r["sources"]:
                self.assertTrue(s["url"].startswith("https://"))
        self.assertIn("https://taza.ae", d["credit"])

    def test_loan_follows_the_date(self):
        self.assertEqual(run("--on", "2026-12-13", "loan", "--price", "2000000")["result"]["ltv"], 0.8)
        self.assertEqual(run("--on", "2019-06-01", "loan", "--price", "2000000")["result"]["ltv"], 0.75)

    def test_rent(self):
        d = run("rent", "--current", "100000", "--index", "120000")
        self.assertEqual(d["result"]["max_increase_pct"], 5)

    def test_unknown_rule_fails(self):
        p = subprocess.run([sys.executable, SCRIPT, "rule", "no.such.rule"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
