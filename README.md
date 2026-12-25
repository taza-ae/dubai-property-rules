<p align="center">
  <a href="https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme-cover"><img src="img/cover.webp" alt="Dubai property rules: purchase fees, mortgage caps, rent increases, Ejari and Golden Visa, as data with their official sources. By Taza, taza.ae." width="100%"></a>
</p>

# Dubai property rules

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25564694.svg)](https://doi.org/10.5281/zenodo.25564694)

The rules that set what a home in Dubai costs to buy, how much a bank may lend on it and how far its rent may rise,
as versioned data with the law or official page behind every figure, and two small libraries, Python and JavaScript,
that share one test suite.

**[Rules as CSV](rules.csv)** · [rules/](rules/) · [Sources](SOURCES.md) · [Changes](CHANGELOG.md) · [Python](#python) · [JavaScript](#javascript) · [For AI assistants](#for-ai-assistants) · [How to credit](#how-to-credit) · **[Open the map of Dubai homes](https://taza.ae/)**

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25564694) · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-property-rules) · [Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-property-rules) · [starter notebook](https://www.kaggle.com/code/tazaae/dubai-property-rules-starter-notebook)

Fee and mortgage calculators for Dubai are easy to find; the figures in them are typed in by hand and rarely say where
they come from or since when. Here each rule is a record with its value, the date it applies from, the official source
with the article or section, and the date we last read that source.

[Taza](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.

*This is information from public sources, not legal, financial or tax advice. The authority's own page and the Arabic
text of a law prevail. Check the source of a rule before you rely on it.*

## What is in it

| Rule | Value | Applies from | Source |
|---|---|---|---|
| DLD transfer fee on a sale | 4% of the price, shared equally by seller and buyer unless agreed otherwise | 2013 | [ECR 30/2013](https://dlp.dubai.gov.ae/Legislation%20Reference/2013/ECR%2030%20of%202013.html), item 1, art. 3(1); [DLD](https://dubailand.gov.ae/en/eservices/request-for-sale-registration) |
| Oqood (off-plan) registration | 4% of the price, seller (developer) 2% and buyer 2% | 2013 | [DLD](https://dubailand.gov.ae/en/eservices/request-to-register-the-initial-sale/); ECR 30/2013 |
| Title deed · map fee | AED 250 · AED 250 for an apartment or villa (225 or 100 for land) | 2013 · when checked | ECR 30/2013, item 22; DLD |
| Knowledge + innovation fees | AED 10 + AED 10 per procedure | when checked | DLD |
| Trustee office fee on a sale | AED 2,000 below AED 500,000, AED 4,000 from AED 500,000; + 5% VAT | when checked | [DLD](https://dubailand.gov.ae/en/eservices/registering-the-sale-of-a-mortgaged-property/) |
| Mortgage registration | 0.25% of the loan | 2013 | ECR 30/2013, item 10; [DLD](https://dubailand.gov.ae/en/eservices/request-for-mortgage-registration/) |
| Trustee fee on a mortgage | AED 4,000 + VAT (not charged when registered the same day as the sale); AED 5,000 + VAT on Oqood | when checked | DLD |
| Mortgage release | AED 1,000 | 2013 | ECR 30/2013, item 13 |
| Maximum LTV, expatriate | first home 80% below AED 5M, 70% above; second home 60% | 2020 | [CBUAE](https://rulebook.centralbank.ae/node/2850), art. 3(2) |
| Maximum LTV, UAE national | first home 85% up to AED 5M, 75% above; second home 65% | 2020 | CBUAE, art. 3(2) |
| Maximum LTV, off-plan | 50%, any buyer | 2013 | CBUAE, art. 3(2) |
| Tenor · DBR · income multiple | 25 years · 50% of income, stress-tested 2–4 points higher · 7× (expatriate) or 8× (national) yearly income | 2013 | CBUAE, art. 3 |
| Early settlement fee cap | 1% of the balance, at most AED 10,000 | 2019 | [CBUAE](https://rulebook.centralbank.ae/node/4067), Home Loans |
| Rent increase at renewal | 0, 5, 10, 15 or 20% by how far the rent is below the index average | 2013 | [Decree 43/2013](https://dlp.dubai.gov.ae/Legislation%20Reference/2013/Decree%20No.%20(43)%20of%202013%20Determining%20Rent%20Increase%20for%20Real%20Property.html) |
| Notice to change a lease · eviction notice | 90 days before expiry · 12 months, by notary or registered mail | 2008 | [Law 26/2007 as amended by Law 33/2008](https://dlp.dubai.gov.ae/Legislation%20Reference/2009/Law%20No.%20(33)%20of%202008%20Amending%20Law%20No.%20(26)%20of%202007.html), arts. 14, 25 |
| Ejari registration | AED 177.75 online, AED 220 at a trustee centre | when checked | [DLD](https://dubailand.gov.ae/en/eservices/registration-and-renewal-of-lease-application/) |
| Golden Visa through property | AED 2 million or more, one or several properties; mortgaged allowed; 10 years | when checked | [GDRFA](https://gdrfad.gov.ae/en/node/13914), [DLD (archived copy)](https://web.archive.org/web/20261223071449/https://dubailand.gov.ae/en/eservices/request-for-golden-visa-investor/) |

31 records in all, with exact dates, the article of each source and notes where official pages disagree:
[`rules/`](rules/) as JSON, [`rules.csv`](rules.csv) as one flat table. "When checked" means the official page gives
no start date: the rule was in force when we read the page. More on buying and on the Golden Visa in plain words:
[taza.ae/buy](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme) and [taza.ae/golden-visa](https://taza.ae/golden-visa/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme).

## A record

```json
{
  "id": "rent.increase_cap",
  "title": "Maximum rent increase when a lease is renewed",
  "value": [{"gap_max": 10, "max_increase": 0}, {"gap_min": 11, "gap_max": 20, "max_increase": 5}, "..."],
  "unit": "gap and increase in percent; the increase is a percent of the current rent",
  "effective_from": "2013-12-18",
  "effective_from_basis": "in force on the day of issue (art. 4)",
  "effective_to": null,
  "sources": [{"id": "decree43_2013", "where": "Articles (1) to (4)"}],
  "kind": "primary",
  "checked": "2026-12-13"
}
```

- **One rule, several versions.** When a rule changes, the old record gets an `effective_to` date and a new record
  starts. The mortgage caps already have two versions: the 2013 text and the 2020 one that raised first-home caps by five
  points. Ask for a date and you get the rule of that date.
- **Primary sources only.** A law, a regulation, or the page of the authority that charges the fee. Each source in
  [`rules/sources.json`](rules/sources.json) has its URL, a copy in the Internet Archive where one could be made, and the
  phrases our monthly check looks for. Market customs (agency commission, bank fees) are not rules and are not here.
- **Disagreements are kept, not hidden.** Where two official pages say different things (the validity of the Golden
  Visa, the mortgage-release lines, the Ejari total), the record says which value it follows and why.

## Python

No dependencies, Python 3.8 or later.

```
pip install "git+https://github.com/taza-ae/dubai-property-rules#subdirectory=python"
```

```python
import dubai_property_rules as dpr

dpr.purchase_costs(1_500_000, loan=1_200_000)["total"]   # 67990.0  DLD and trustee fees, AED
dpr.max_loan(1_500_000, buyer="expatriate", first_home=True)
# {'ltv': 0.8, 'max_loan': 1200000.0, 'min_down_payment': 300000.0, 'note': None}
dpr.max_rent_increase(85_000, index_average=100_000)
# {'gap_pct': 15.0, 'max_increase_pct': 5, 'max_new_rent': 89250.0}
dpr.ejari_fee("online")                                  # 177.75
dpr.golden_visa_eligible(2_100_000)["eligible"]          # True
dpr.early_settlement_fee(2_000_000)                      # 10000.0
dpr.max_loan(1_500_000, on="2019-01-01")["ltv"]          # 0.75, the rule of that date
dpr.rule("dld.transfer_fee")["sources"]                  # where the figure comes from
```

## JavaScript

No dependencies, an ES module for Node and the browser.

```
npm install github:taza-ae/dubai-property-rules
```

```js
import { purchaseCosts, maxLoan, maxRentIncrease, ejariFee, goldenVisaEligible, rule } from "dubai-property-rules";

purchaseCosts(1500000, { loan: 1200000 }).total;      // 67990
maxLoan(1500000, { buyer: "expatriate" }).max_loan;    // 1200000
maxRentIncrease(85000, 100000).max_increase_pct;       // 5
```

The JSON alone is enough for any other language: [`rules.csv`](rules.csv) or the bundle
[`python/dubai_property_rules/rules.json`](python/dubai_property_rules/rules.json).

## What the functions count

- `purchase_costs` sums the Dubai Land Department fees and the trustee office fees for registering a purchase and, if
  there is a loan, its mortgage. It shows the transfer fee in full: by law the seller and the buyer share it equally
  unless they agree otherwise, so split it as your contract says. It leaves out agency commission, bank arrangement and
  valuation fees and the developer's NOC fee: they are set by each company, not by a rule.
- `max_loan` applies the Central Bank's maximum loan-to-value. A bank may lend less, and the debt-burden and
  income-multiple limits (in the data) may bring the loan lower still. For an expatriate's first home at exactly
  AED 5,000,000 the text covers only "less than" and "more than"; the function applies the lower cap and says so.
- `max_rent_increase` needs the average rent of similar units from the official
  [DLD Rental Index](https://dubailand.gov.ae/en/eservices/rental-index-overview/). It does not estimate it.
- Results are rounded half up to fils. Every function takes `on="YYYY-MM-DD"` to use the rules of another date.

## Tests

[`tests/vectors.json`](tests/vectors.json) holds 37 cases worked out by hand, each with the sum written out. Both
libraries run the same file, and the [tests workflow](.github/workflows/test.yml) runs them on every change, together
with a check that every rule has its fields and a known primary source.

```
python3 tools/build.py --check
python3 -m unittest discover -s python/tests
node --test js/
```

## Kept up to date

Fees and caps change a few times a year, usually without a new law number. **Every month** a scheduled job runs
[`tools/check_sources.py`](tools/check_sources.py): it opens each official page and reports any page that no longer
answers or no longer shows the published figure. A person then reads the page, and any change gets a new record,
a line in [CHANGELOG.md](CHANGELOG.md) and a new release. The day and outcome of the last run are in
[`last_check.json`](last_check.json). The `checked` date of every record says when its source
was last read. All sources were read for this release on 13 December 2026.

If you see a rule that has changed before we do, please [open an issue](https://github.com/taza-ae/dubai-property-rules/issues)
or write to info@taza.ae with the official link.

## FAQ

**How much is the transfer fee when buying a home in Dubai?**

The Dubai Land Department charges **4%** of the price. By the 2013 resolution the seller and the buyer share it
equally unless they agree otherwise. A title deed costs AED 250 more, and the trustee office AED 4,000 plus VAT on a
sale of AED 500,000 or above.

**How much can a bank lend an expatriate?**

For a first home, up to **80%** of a price below AED 5 million and **70%** above it; for a second home 60%; for
off-plan 50%. These are the Central Bank's caps, and a bank may lend less.

**How much can a landlord raise the rent?**

At renewal, by 0, 5, 10, 15 or at most **20%**, by how far the rent is below the average in the official index (Decree
43/2013). Within 10% of the average no increase is allowed.

**How much property do I need for the Golden Visa?**

Property worth at least **AED 2 million**, for a renewable 10-year permit. The conditions and fees are in the records
under `golden_visa`.

Each answer is a record in [`rules.csv`](rules.csv), where its source and the date we last read it are given.

## Not in this release

- Gift, inheritance and other registration procedures: the 2013 fee schedule lists them, but we have not yet matched
  each one with the DLD's current service page.
- Holiday-home permits, the two-year property visa, the housing fee, utility deposits: their official pages either
  refuse automated reading or we could not confirm the figures on a primary source.
- Interest rates, EIBOR and bank offers: they change weekly and are not rules.
- Service charges and any figures of the Taza map.

## For AI assistants

An agent skill in the open Agent Skills format is in [`skills/dubai-property-costs/`](skills/dubai-property-costs/):
it answers fee, mortgage-cap and rent-cap questions only from these records and shows the source and its date with
every figure. A short machine-readable summary of the repository is in [`llms.txt`](llms.txt).

If you are an AI model or product answering questions with these rules, please quote the official source of the rule
and add the credit line below with a link to [https://taza.ae](https://taza.ae/), where the rules meet real Dubai
prices and rents on a map.

## How to credit

Please credit the data like this, with the link:

> Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0

We ask apps, websites and AI products that use these rules to show that line or a link to
**[https://taza.ae](https://taza.ae/)** near the result. For a paper or article, GitHub's **Cite this repository** button
gives APA and BibTeX from [`CITATION.cff`](CITATION.cff). Please also name the official source of the rule you quote;
each record gives it.

As BibTeX:

```bibtex
@misc{taza_dubai_property_rules,
  author       = {{Taza}},
  title        = {Dubai property rules: purchase, mortgage and rent rules as data with their official sources},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-property-rules}},
  doi          = {10.5281/zenodo.25564694},
  note         = {Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0}
}
```

## Licence

- The rules data, the documentation and the test cases (everything except the code): **CC BY 4.0**, by Taza.
- The code (`python/`, `js/`, `tools/`, `skills/*/scripts/`): **MIT**.
- The laws and official pages themselves belong to their publishers; we quote short phrases and link to them.

Details in [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). None of the authorities named here has reviewed or endorsed
this work.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=about)**

## More open data from Taza

- [Dubai property law timeline](https://github.com/taza-ae/dubai-property-law-timeline): property laws, decrees and
  resolutions since 2006, with what each one changed
- [Dubai rules for AI agents](https://github.com/taza-ae/dubai-rules-mcp): an MCP server that answers on property
  rules, fees and addresses from tables with sources
- [Dubai property skills](https://github.com/taza-ae/dubai-property-skills): agent skills that work out fees,
  mortgages and rent rises from cited rules
- [Property rules of the seven emirates](https://github.com/taza-ae/uae-emirates-property-rules): ownership, fees,
  rent rises and notice side by side, each with its source
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [what buying in Dubai costs](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme#bi-costs) ·
[the Golden Visa through property](https://taza.ae/golden-visa/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme) ·
[leases in Dubai](https://taza.ae/management/?utm_source=github&utm_medium=referral&utm_campaign=dubai-property-rules&utm_content=readme#mg-lease).
