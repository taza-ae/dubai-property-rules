#!/usr/bin/env python3
"""Answer Dubai fee, mortgage-cap and rent-cap questions from this repository's cited rules.

Stdlib only. Prints JSON: the result, then every rule it used with that rule's
start date and its official sources (url, archived copy, date last checked).

  python3 rules.py purchase --price 1500000 [--loan 1200000] [--off-plan] [--not-same-day]
  python3 rules.py loan --price 2000000 [--buyer expatriate|uae_national] [--second-home] [--off-plan]
  python3 rules.py rent --current 100000 --index 120000
  python3 rules.py ejari [--channel online|trustee_centre]
  python3 rules.py golden-visa --value 2000000 [--own-share 1000000]
  python3 rules.py early-settlement --outstanding 500000
  python3 rules.py rule <rule-id>
  python3 rules.py list

Every command takes --on YYYY-MM-DD to use the rules in force on that date.
Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "python")))

import dubai_property_rules as dpr  # noqa: E402

CREDIT = "Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0"


def cite(rule_id, on):
    r = dpr.rule(rule_id, on)
    out = {"rule": rule_id, "title": r["title"], "value": r["value"], "unit": r.get("unit"),
           "effective_from": r["effective_from"], "effective_to": r["effective_to"],
           "checked": r.get("checked"), "sources": []}
    if r.get("note"):
        out["note"] = r["note"]
    for s in r["sources"]:
        rec = dpr.source(s["id"])
        out["sources"].append({"title": rec["title"], "publisher": rec.get("publisher"),
                               "url": rec["url"], "where": s.get("where"),
                               "archive": rec.get("archive"), "checked": rec.get("checked")})
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--on", help="date YYYY-MM-DD, default today")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("purchase")
    a.add_argument("--price", type=float, required=True)
    a.add_argument("--loan", type=float, default=0)
    a.add_argument("--off-plan", action="store_true")
    a.add_argument("--not-same-day", action="store_true",
                   help="mortgage not registered on the day of the transfer")
    a.add_argument("--kind", default="apartment_or_villa",
                   choices=["apartment_or_villa", "land_unified_map", "land_outside_dm"])
    a = sub.add_parser("loan")
    a.add_argument("--price", type=float, required=True)
    a.add_argument("--buyer", default="expatriate", choices=["expatriate", "uae_national"])
    a.add_argument("--second-home", action="store_true")
    a.add_argument("--off-plan", action="store_true")
    a = sub.add_parser("rent")
    a.add_argument("--current", type=float, required=True, help="yearly rent now")
    a.add_argument("--index", type=float, required=True,
                   help="average rent of similar units in the official DLD Rental Index")
    a = sub.add_parser("ejari")
    a.add_argument("--channel", default="online", choices=["online", "trustee_centre"])
    a = sub.add_parser("golden-visa")
    a.add_argument("--value", type=float, required=True)
    a.add_argument("--own-share", type=float)
    a = sub.add_parser("early-settlement")
    a.add_argument("--outstanding", type=float, required=True)
    a = sub.add_parser("rule")
    a.add_argument("id")
    sub.add_parser("list")
    args = p.parse_args(argv)
    on = args.on or dpr._today()

    if args.cmd == "list":
        seen, rows = set(), []
        for r in dpr.data["rules"]:
            if r["id"] not in seen:
                seen.add(r["id"])
                rows.append({"rule": r["id"], "title": r["title"]})
        print(json.dumps({"rules": rows, "credit": CREDIT}, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "purchase":
        result = dpr.purchase_costs(args.price, loan=args.loan, off_plan=args.off_plan,
                                    property_kind=args.kind,
                                    mortgage_same_day=not args.not_same_day, on=on)
        used = [l["rule"] for l in result["lines"]]
        if any("VAT" in l["label"] for l in result["lines"]):
            used.append("uae.vat_rate")
    elif args.cmd == "loan":
        result = dpr.max_loan(args.price, buyer=args.buyer, first_home=not args.second_home,
                              off_plan=args.off_plan, on=on)
        used = ["cbuae.ltv"]
    elif args.cmd == "rent":
        result = dpr.max_rent_increase(args.current, args.index, on=on)
        used = ["rent.increase_cap", "rent.change_notice"]
    elif args.cmd == "ejari":
        result = {"fee": dpr.ejari_fee(args.channel, on=on), "channel": args.channel}
        used = ["ejari.registration_fee"]
    elif args.cmd == "golden-visa":
        result = dpr.golden_visa_eligible(args.value, args.own_share, on=on)
        used = ["golden_visa.property_threshold", "golden_visa.validity", "golden_visa.fees"]
    elif args.cmd == "early-settlement":
        result = {"max_fee": dpr.early_settlement_fee(args.outstanding, on=on)}
        used = ["cbuae.early_settlement_fee_cap"]
    else:
        result, used = None, [args.id]

    rules = []
    for rid in dict.fromkeys(used):
        rules.append(cite(rid, on))
    print(json.dumps({"on": on, "result": result, "rules": rules, "credit": CREDIT},
                     indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyError, ValueError) as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(2)
