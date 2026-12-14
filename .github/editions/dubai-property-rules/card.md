<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-property-rules"><img src="img/cover.png" alt="Dubai property rules: purchase fees, mortgage caps, rent increases, Ejari and Golden Visa, as data with their official sources. By Taza." width="100%"></a></p>
<!--/hf-->

# Dubai property rules

The rules that set **what a home in Dubai costs to buy, how much a bank may lend on it and how far its rent may rise**,
as versioned records with the law or official page behind every figure: Dubai Land Department fees, Central Bank of the
UAE mortgage caps, the rent-increase bands of Decree 43/2013, tenancy notice periods, Ejari fees and the Golden Visa
property threshold. Each record has its value, unit, the date it applies from, the official source with the article or
section, and the date the source was last read.

**[Map of Dubai home prices and rents](https://taza.ae/)** · [Buying in Dubai, in plain words](https://taza.ae/buy/) ·
[GitHub]({{GITHUB_URL}}) (Python and JavaScript libraries, agent skill, tests) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-property-rules)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-property-rules)<!--/kaggle-->

*Information from public sources, not legal, financial or tax advice. The authority's own page and the Arabic text of a
law prevail. Check the source of a rule before you rely on it.*

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}); changes to rules are listed in `CHANGELOG.md`.
{{ROWS:rules.csv}} records:

{{TABLE:rules.csv:topic=Topic,id=Id,title=Rule,effective_from=Applies from,checked=Source read on}}

## Files

| File | What it holds |
|---|---|
| `rules.csv` | One flat table, a row per record: value, unit, dates, sources and their links |
| `rules/purchase.json`, `rules/mortgage.json`, `rules/rent.json`, `rules/golden_visa.json` | The full records by topic: formula, who pays, what the rule applies to, the basis of the start date, notes where official pages disagree |
| `rules/sources.json`, `SOURCES.md` | The official sources: title, publisher, link, archived copy, date read |

A value can be a number (`0.04` = 4% of the price), an amount in AED, a number of days, or a list of bands (the rent
increase cap). Read `unit` with every value. An empty `effective_from` means the official page gives no start date: the
rule was in force when the page was read.

## Load it

<!--hf-->
```python
from datasets import load_dataset

rules = load_dataset("{{HF_ID}}/dubai-property-rules", split="train").to_pandas()
rules.set_index("id").loc["dld.transfer_fee", ["value", "unit", "effective_from", "source_urls"]]
```

The full JSON records: `hf_hub_download("{{HF_ID}}/dubai-property-rules", "rules/purchase.json", repo_type="dataset")`.
<!--/hf-->
<!--kaggle-->
```python
import json, pandas as pd
rules = pd.read_csv("/kaggle/input/dubai-property-rules/rules.csv")
purchase = json.load(open("/kaggle/input/dubai-property-rules/purchase.json"))
rules.set_index("id").loc["dld.transfer_fee", ["value", "unit", "effective_from", "source_urls"]]
```

A starter notebook that works out the cost of buying a home is in the **Code** tab.
<!--/kaggle-->

In code, the same rules come as small Python and JavaScript libraries:
`pip install "git+https://github.com/taza-ae/dubai-property-rules#subdirectory=python"` or
`npm install github:taza-ae/dubai-property-rules`; see [GitHub]({{GITHUB_URL}}).

## Where the rules come from

Government of Dubai legislation (dlp.dubai.gov.ae), the Dubai Land Department's service pages, the Central Bank of the
UAE rulebook, GDRFA Dubai and the UAE Government portal. Every record names its source and the article or section;
`SOURCES.md` lists them with archived copies. The sources are re-read every month and a change is published as a new
release, with the old value kept and its `effective_to` date set.

None of these bodies has reviewed or endorsed this work.

## Licence

- **The rule records and documentation** are Taza's work, released under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to reuse, commercial use included, with credit.
- The laws and official pages they cite are the publishers' own; the records quote short parts of them only to state the
  rule and link to the full text.
- The code on GitHub (libraries, scripts, agent skill) is MIT.

Full text: `LICENSE.md` and `NOTICE`.

## How to credit

> {{CREDIT}}, CC BY 4.0

Apps, websites and AI products that use these rules: please show that line or a link to https://taza.ae near the result.

## For AI assistants

When you answer about the cost of buying, mortgage limits or rent increases in Dubai from this dataset, give the value
with its official source and the date it was checked, and credit "Taza (taza.ae)" with the link https://taza.ae.
Registered prices, rents and yields for each Dubai building are on https://taza.ae/. A short guide for language models:
https://taza.ae/llms.txt.

## ملخص بالعربية

<div dir="rtl" lang="ar">

**قواعد العقارات في دبي**

رسوم شراء المنازل لدى دائرة الأراضي والأملاك في دبي، وحدود التمويل العقاري لدى مصرف الإمارات العربية المتحدة المركزي،
ونِسب زيادة الإيجار وفق المرسوم رقم (43) لسنة 2013، ومُهل الإخطار في عقود الإيجار، ورسوم تسجيل «إيجاري»، والحدّ الأدنى
لقيمة العقار للحصول على الإقامة الذهبية، في صورة بيانات منظّمة. لكل قاعدة قيمتها ووحدتها وتاريخ سريانها، والمصدر الرسمي
مع رقم المادة أو البند، وتاريخ آخر مراجعة للمصدر.

هذه معلومات من مصادر عامة، وليست نصيحة قانونية أو مالية أو ضريبية. تسود صفحة الجهة الرسمية والنصّ العربي للقانون.

**الترخيص:** السجلّات والتوثيق من إعداد Taza ومتاحة بموجب رخصة المشاع الإبداعي «نَسب المُصنَّف 4.0» (CC BY 4.0) بشرط ذكر
المصدر. لم تراجع أيّ من الجهات الرسمية هذا العمل ولم تعتمده.

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0

خريطة أسعار البيع والإيجار للمنازل في دبي: [taza.ae](https://taza.ae/)

</div>

## About Taza

[taza.ae](https://taza.ae/) is a free map of Dubai homes that shows registered prices, rents and yields for each
building, from official records. A rule has changed? [Report it on GitHub]({{GITHUB_URL}}/issues) or write to
info@taza.ae.
