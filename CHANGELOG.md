# Changes

Each release of the rules, and below it each change of a rule in the law or on an official page, with its source.

## Releases

### v1.0.4 (25 December 2026)

No figure changed.

- The Dubai Land Department took its Golden Visa service page off dubailand.gov.ae (seen on 25 December 2026: the
  address answers "Page Not Found" and the service is not in DLD's list of services). The three Golden Visa records now
  name GDRFA Dubai's live page first and, for the DLD wording and the DLD fees, the copy of the DLD page that the
  Internet Archive took on 23 December 2026. The fees record says that no live official page lists DLD's part of the
  fees any more.
- Both sources were read again on 25 December 2026 and carry that date in `rules/sources.json`. The `checked` date of
  the three records stays 13 December 2026, the day the rule was first read.

### v1.0.3 (24 December 2026)

No rule changed.

- The sources are now checked by a scheduled job once a month, as the README says. It opens every official page a script
  can read, reports the ones that moved or lost a figure we rely on, and writes the day and the outcome to
  `last_check.json`.
- The Python and JavaScript packages carry the number of the release again. Their code did not change.
- Hugging Face and Kaggle cards: the text of 23 December, with the archive on Zenodo linked.
- Checks of the links and of the release number on every push.

### v1.0.2 (17 December 2026)

- Editions on other platforms: the DOI on the cards, the update frequency, file descriptions, and an Arabic summary
  that reads on Kaggle. No change in the rules or the code; the Python and JavaScript packages stay at 1.0.1.

### v1.0.1 (17 December 2026)

- First release archived on Zenodo, with a DOI. No change in the data.
- README: short FAQ, BibTeX, links to the editions on other platforms and to the rest of Taza's open data. No data
  changed.

### v1.0.0 (13 December 2026)

First release. 31 rule records from 15 official sources, all read on 13 December 2026: Dubai Land Department fees on
a sale, an off-plan sale and a mortgage; trustee office fees; the Central Bank's loan-to-value caps (both versions),
tenor, debt-burden, income-multiple and home-loan fee caps; the rent-increase bands of Decree 43/2013 and the notice
periods of the tenancy law; Ejari fees; the Golden Visa property threshold, its conditions and fees. Python and
JavaScript libraries with 37 shared test cases. An agent skill (`skills/dubai-property-costs/`) that answers only
from the cited records, and `llms.txt`.

## Rule changes on record

| Date | Rule | Change | Source |
|---|---|---|---|
| 2020-04-08 | `cbuae.ltv` | First-home caps raised by five points: expatriates 75% → 80% below AED 5M and 65% → 70% above; UAE nationals 80% → 85% up to AED 5M and 70% → 75% above. Second homes (60%, 65%) and off-plan (50%) unchanged. | CBUAE Regulations Regarding Mortgage Loans, consolidated version 2 (Board Resolution 31/2/2020) |
| 2020-04-08 | `cbuae.max_age_at_last_payment` | The fixed ages of version 1 (70 for UAE nationals, 65 for expatriates or 70 if self-employed) replaced by each lender's own policy. | as above |
| 2019-10-08 | `cbuae.early_settlement_fee_cap` | Early and partial settlement fee on home loans set back to at most 1% of the outstanding balance or AED 10,000, whichever is less. | CBUAE Notice 3986/2019 |
| 2013-12-28 | `cbuae.*` | Regulations Regarding Mortgage Loans (Circular 31/2013) take effect. | CBUAE Rulebook |
| 2013-12-18 | `rent.increase_cap` | Decree 43/2013 sets the bands of 0 to 20%. | Decree No. 43 of 2013 |
| 2013-09-18 | `dld.*` | Executive Council Resolution 30/2013 sets the DLD fee schedule, including the 4% sale fee shared equally by seller and buyer. | ECR No. 30 of 2013 |
| 2008-12-01 | `rent.change_notice`, `rent.eviction_notice` | Law 33/2008 rewrites arts. 14 and 25 of the tenancy law: 90 days' notice to change terms, 12 months' notice of eviction on the grounds of art. 25(2). | Law No. 33 of 2008 |
