# %% [markdown]
# # Dubai property rules: starter notebook
#
# Purchase fees, mortgage caps and rent increase bands of Dubai as data, each with its official source and the date it
# applies from. Made by [Taza](https://taza.ae/).
#
# [Taza](https://taza.ae/): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
#
# GitHub (with Python and JavaScript libraries): [taza-ae/dubai-property-rules](https://github.com/taza-ae/dubai-property-rules) ·
# Buying in Dubai in plain words: [taza.ae/buy](https://taza.ae/buy/)
#
# *Information from public sources, not legal, financial or tax advice. Check the source of a rule before you rely on it.*

# %%
import glob
import json

import matplotlib.pyplot as plt
import pandas as pd

pd.set_option("display.max_colwidth", 90)


def find(name):
    """Path of a file of the dataset on Kaggle; elsewhere its GitHub address."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return hits[0]
    return f"https://raw.githubusercontent.com/taza-ae/dubai-property-rules/main/{name}"


rules = pd.read_csv(find("rules.csv"))
current = rules[rules["effective_to"].isna()].set_index("id")


def rule(rule_id):
    """The value of a rule in force, parsed from its text form."""
    v = current.loc[rule_id, "value"]
    try:
        return json.loads(v)
    except (TypeError, ValueError):
        return v


print(len(rules), "records,", len(current), "in force")
rules[["topic", "id", "title", "effective_from", "checked"]]

# %% [markdown]
# ## Every rule has a source
#
# The transfer fee, with the law and the DLD page behind it:

# %%
current.loc["dld.transfer_fee", ["title", "value", "unit", "effective_from", "sources", "source_urls"]]

# %% [markdown]
# ## What it costs to register a purchase
#
# A ready apartment bought for AED 1,500,000 by an expatriate buyer, first home, with the largest mortgage the Central
# Bank allows. Government and trustee lines only: agency commission, bank fees and the developer's NOC are not rules
# and are not here.

# %%
price = 1_500_000
buyer, home = "expatriate", "first"

ltv_bands = [b for b in rule("cbuae.ltv") if b["buyer"] == buyer and b["home"] == home]
ltv = next(b["ltv_max"] for b in ltv_bands
           if price < b.get("property_value_lt", float("inf")) and price > b.get("property_value_gt", -1))
loan = price * ltv
vat = rule("uae.vat_rate")
trustee_sale = next(b["fee"] for b in rule("dld.trustee_fee_sale") if price >= b.get("sale_value_gte", 0)
                    and price < b.get("sale_value_lt", float("inf")))

lines = [
    ("Transfer fee (both sides together)", rule("dld.transfer_fee") * price, "dld.transfer_fee"),
    ("Title deed", rule("dld.title_deed_fee"), "dld.title_deed_fee"),
    ("Map", rule("dld.map_fee")["apartment_or_villa"], "dld.map_fee"),
    ("Knowledge + innovation", rule("dld.knowledge_fee") + rule("dld.innovation_fee"), "dld.knowledge_fee"),
    ("Trustee office, sale, with VAT", trustee_sale * (1 + vat), "dld.trustee_fee_sale"),
    (f"Mortgage registration on AED {loan:,.0f}", rule("dld.mortgage_registration_fee") * loan, "dld.mortgage_registration_fee"),
    ("Trustee office, mortgage, with VAT", rule("dld.trustee_fee_mortgage")["completed"] * (1 + vat), "dld.trustee_fee_mortgage"),
]
costs = pd.DataFrame(lines, columns=["line", "aed", "rule"])
costs["source"] = costs["rule"].map(current["source_urls"].str.split().str[0])
print(f"Largest loan: {ltv:.0%} of the price = AED {loan:,.0f}; down payment AED {price - loan:,.0f}")
print(f"Registration costs, buyer and seller together: AED {costs.aed.sum():,.0f} ({costs.aed.sum() / price:.2%} of the price)")
costs

# %% [markdown]
# Who pays is in each record. The transfer fee, for example (and the mortgage trustee fee is not charged when the
# mortgage is registered the same day as the sale: see its record):

# %%
def load_json(name):
    path = find(name)
    if path.startswith("http"):
        import urllib.request
        path = urllib.request.urlopen(f"https://raw.githubusercontent.com/taza-ae/dubai-property-rules/main/rules/{name}")
        return json.load(path)
    return json.load(open(path))


purchase = load_json("purchase.json")
next(r["payer"] for r in purchase["rules"] if r["id"] == "dld.transfer_fee")

# %% [markdown]
# ## How far a rent may rise at renewal
#
# Decree 43/2013: the cap depends on how far the current rent is below the average rent of similar homes in the
# Rental Index.

# %%
def max_increase(rent, index_average):
    gap = (index_average - rent) / index_average * 100
    for band in rule("rent.increase_cap"):
        low = band.get("gap_min", band.get("gap_gt", -1e9))
        high = band.get("gap_max", 1e9)
        if gap <= high and (gap >= low if "gap_min" in band else gap > low):
            return band["max_increase"]
    return 0


for rent in (80_000, 72_000, 64_000, 56_000):
    print(f"Rent AED {rent:,} against an index average of AED 80,000: up to {max_increase(rent, 80_000)}%")

# %%
gaps = list(range(0, 61))
caps = [max_increase(100 - g, 100) for g in gaps]
fig, ax = plt.subplots(figsize=(8, 3.5))
ax.step(gaps, caps, where="post", color="#0f3b5f", linewidth=2.5)
ax.set_xlabel("Current rent below the index average, %")
ax.set_ylabel("Largest increase allowed, %")
ax.set_title("Dubai rent increase bands (Decree 43/2013)")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0", fontsize=8, color="#555")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Next steps
#
# - What homes cost and rent, building by building, from registered deals: [taza.ae](https://taza.ae/).
# - Yield after the service charge by area: [dubai-net-rental-yields](https://github.com/taza-ae/dubai-net-rental-yields).
#
# **Credit:** Source: Taza (https://taza.ae), dubai-property-rules, CC BY 4.0.
