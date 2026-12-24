"""The monthly source check, without the network: python3 -m unittest discover -s tests"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_sources as cs  # noqa: E402


class MonthlyCheck(unittest.TestCase):
    def test_the_promise_is_scheduled(self):
        """The README says every month: a workflow has to run the check on one day of every month."""
        with open(os.path.join(ROOT, ".github", "workflows", "check-sources.yml"), encoding="utf-8") as f:
            text = f.read()
        self.assertRegex(text, r'cron: "\d+ \d+ \d+ \* \*"')
        self.assertIn("tools/check_sources.py --report report.md --record", text)

    def test_text_of_a_page_is_compared_without_markup(self):
        page = cs.norm("<p>Buyer:&nbsp;<b>2%</b>\n of the seller\u2019s price</p>")
        self.assertIn(cs.norm("Buyer: 2% of the seller's price"), page)

    def test_a_missing_phrase_reaches_the_report(self):
        text = cs.report([("dld_sale", "https://dubailand.gov.ae/", "no longer shows the figure we read", ["2% of the sale"])])
        self.assertIn("- [ ] `dld_sale` <https://dubailand.gov.ae/>", text)
        self.assertIn("missing: `2% of the sale`", text)

    def test_nothing_to_say_is_an_empty_report(self):
        self.assertEqual(cs.report([]), "")


if __name__ == "__main__":
    unittest.main()
