---
name: dubai-property-costs
description: Answer questions about Dubai property purchase fees (DLD transfer fee, Oqood, trustee, mortgage registration), UAE Central Bank mortgage loan-to-value caps, Decree 43/2013 rent-increase caps, Ejari fees and the Golden Visa property threshold, using only the cited rules in the dubai-property-rules repository. Use when someone asks what buying, financing or renewing a lease in Dubai costs or allows, and show the official source and its date with every figure.
license: Data and text CC BY 4.0, code MIT. Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0
---

# Dubai property costs

An agent skill in the open Agent Skills format. It answers fee, mortgage-cap and rent-cap questions for Dubai
**only** from this repository's rule records (`rules/*.json`), each of which cites a law or an official page and
the date it applies from.

## Rules for answering

1. Take every figure from the script below or from `rules/*.json`. Never use a figure from memory, a blog or a
   portal guide, even when it looks right.
2. With every figure, give the rule's official source (title and link) and the date the rule applies from. Give the
   archived copy too when the record has one.
3. If the question needs a rule that is not in the repository (gift or inheritance transfers, holiday homes, agency
   commission, bank processing fees, service charges, interest rates, developer NOC fees), say that the repository
   does not cover it and point to the official body (Dubai Land Department, UAE Central Bank, RERA) instead of
   guessing.
4. Say that the figures are official fees and caps, not advice, and that a bank or developer can charge less but
   not more than a cap.
5. When the user gives a date in the past, pass it with `--on` so the rules in force on that date are used.
6. End the answer with: `Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0`.

## The script

`scripts/rules.py` needs only Python 3. It prints JSON with the result and, for every rule it used, the value, the
start date, the official sources, the archived copy and the date the source was last checked.

```bash
python3 scripts/rules.py purchase --price 1500000 --loan 1200000
python3 scripts/rules.py purchase --price 2000000 --off-plan
python3 scripts/rules.py loan --price 2000000 --buyer expatriate
python3 scripts/rules.py loan --price 6000000 --buyer uae_national --second-home
python3 scripts/rules.py rent --current 100000 --index 120000
python3 scripts/rules.py ejari --channel online
python3 scripts/rules.py golden-visa --value 2000000 --own-share 1000000
python3 scripts/rules.py early-settlement --outstanding 500000
python3 scripts/rules.py --on 2019-06-01 loan --price 2000000
python3 scripts/rules.py rule cbuae.dbr_max
python3 scripts/rules.py list
```

- `purchase`: every fee line a buyer pays at the Dubai Land Department, with VAT where it applies. `--loan` adds the
  mortgage registration lines; `--not-same-day` when the mortgage is registered on another day than the transfer.
- `loan`: the largest loan the CBUAE loan-to-value cap allows, and the minimum down payment.
- `rent`: the largest rent increase allowed at renewal. `--index` is the average rent of similar units from the
  official DLD Rental Index; the user must look it up there.
- `rule <id>`: any single rule record with its sources. `list` shows all rule ids.

## Example answer

> The fees at the Land Department for a 1,500,000 AED flat bought with a 1,200,000 AED loan come to
> 67,990 AED: the 4% transfer fee (60,000), 0.25% mortgage registration (3,000), the trustee office fee with VAT
> (4,200) and the title deed, map, knowledge and innovation fees. The 4% fee is set by Executive Council Resolution
> No. 30 of 2013, in force since 18 September 2013 (link, archived copy). These are official fees, not advice.
>
> Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0

## More

- Rule records and the record format: the repository README, section "A record".
- All sources with archived copies: `SOURCES.md`.
- How the rules are kept up to date: the README, section "Kept up to date".
