// Dubai purchase, mortgage and rent rules as data, with their official sources.
// By Taza (https://taza.ae). Data CC BY 4.0, code MIT. Not legal or financial advice.
// Every function reads the bundled rules.js, built from the repository's rules/ folder.
import data from "./rules.js";

export { data };
export const version = "1.0.1";

// Round half up to fils (2 decimals), the same way as the Python library.
const money = (x) => Math.floor(x * 100 + 0.5 + 1e-9) / 100;
const today = () => new Date().toISOString().slice(0, 10);

// The record of a rule in force on a date ('YYYY-MM-DD', default today).
export function rule(ruleId, on) {
  on = on || today();
  for (const r of data.rules) {
    if (r.id !== ruleId) continue;
    if (r.effective_from && on < r.effective_from) continue;
    if (r.effective_to && on > r.effective_to) continue;
    return r;
  }
  throw new Error(`no version of ${ruleId} in force on ${on}`);
}

// The source record (title, publisher, url, archive) behind a rule.
export function source(sourceId) {
  return data.sources[sourceId];
}

const v = (id, on) => rule(id, on).value;
const line = (lines, ruleId, label, amount) => lines.push({ rule: ruleId, label, amount: money(amount) });

// Government and trustee fees for registering a purchase, in AED. See the Python docstring.
export function purchaseCosts(price, { loan = 0, offPlan = false, propertyKind = "apartment_or_villa",
  mortgageSameDay = true, on } = {}) {
  if (!(price > 0) || loan < 0) throw new Error("price must be positive and loan not negative");
  const vat = v("uae.vat_rate", on);
  const lines = [];
  if (offPlan) {
    line(lines, "dld.oqood_fee", "Oqood registration fee, 4% of the price", price * v("dld.oqood_fee", on));
  } else {
    line(lines, "dld.transfer_fee", "DLD transfer fee, 4% of the price", price * v("dld.transfer_fee", on));
    line(lines, "dld.title_deed_fee", "Title deed", v("dld.title_deed_fee", on));
    line(lines, "dld.map_fee", "Map fee", v("dld.map_fee", on)[propertyKind]);
    let fee = null;
    for (const b of v("dld.trustee_fee_sale", on)) {
      if (("sale_value_lt" in b && price < b.sale_value_lt) || ("sale_value_gte" in b && price >= b.sale_value_gte)) fee = b.fee;
    }
    line(lines, "dld.trustee_fee_sale", "Trustee office fee + VAT", fee * (1 + vat));
  }
  line(lines, "dld.knowledge_fee", "Knowledge fee", v("dld.knowledge_fee", on));
  line(lines, "dld.innovation_fee", "Innovation fee", v("dld.innovation_fee", on));
  if (loan > 0) {
    line(lines, "dld.mortgage_registration_fee", "Mortgage registration, 0.25% of the loan", loan * v("dld.mortgage_registration_fee", on));
    if (!offPlan) line(lines, "dld.title_deed_fee", "Title deed for the mortgage", v("dld.title_deed_fee", on));
    line(lines, "dld.knowledge_fee", "Knowledge fee (mortgage)", v("dld.knowledge_fee", on));
    line(lines, "dld.innovation_fee", "Innovation fee (mortgage)", v("dld.innovation_fee", on));
    const trustee = v("dld.trustee_fee_mortgage", on);
    if (offPlan) line(lines, "dld.trustee_fee_mortgage", "Trustee fee for the mortgage + VAT", trustee.off_plan * (1 + vat));
    else if (!mortgageSameDay) line(lines, "dld.trustee_fee_mortgage", "Trustee fee for the mortgage + VAT", trustee.completed * (1 + vat));
  }
  return { lines, total: money(lines.reduce((s, l) => s + l.amount, 0)) };
}

// Largest loan the CBUAE LTV caps allow, in AED.
export function maxLoan(price, { buyer = "expatriate", firstHome = true, offPlan = false, on } = {}) {
  if (!(price > 0)) throw new Error("price must be positive");
  if (buyer !== "expatriate" && buyer !== "uae_national") throw new Error("buyer must be 'expatriate' or 'uae_national'");
  const home = offPlan ? "off_plan" : firstHome ? "first" : "second_or_investment";
  const rows = v("cbuae.ltv", on);
  let ltv = null, note = null;
  for (const r of rows) {
    if (r.home !== home || (r.buyer !== buyer && r.buyer !== "any")) continue;
    if ("property_value_lt" in r && !(price < r.property_value_lt)) continue;
    if ("property_value_lte" in r && !(price <= r.property_value_lte)) continue;
    if ("property_value_gt" in r && !(price > r.property_value_gt)) continue;
    ltv = r.ltv_max;
    break;
  }
  if (ltv === null) {
    ltv = Math.min(...rows.filter((r) => r.home === home && r.buyer === buyer).map((r) => r.ltv_max));
    note = "price not covered by the wording of the regulation; the lower cap is applied";
  }
  const loan = money(price * ltv);
  return { ltv, max_loan: loan, min_down_payment: money(price - loan), note };
}

// Highest rent allowed at renewal under Decree 43/2013.
export function maxRentIncrease(currentRent, indexAverage, { on } = {}) {
  if (!(currentRent > 0) || !(indexAverage > 0)) throw new Error("rents must be positive");
  const gap = ((indexAverage - currentRent) / indexAverage) * 100;
  let increase = 0;
  for (const b of v("rent.increase_cap", on)) {
    if ("gap_gt" in b) { if (gap > b.gap_gt) increase = b.max_increase; }
    else if ("gap_min" in b) { if (b.gap_min - 1 < gap && gap <= b.gap_max) increase = b.max_increase; }
  }
  return { gap_pct: money(gap), max_increase_pct: increase, max_new_rent: money(currentRent * (1 + increase / 100)) };
}

// Ejari registration fee in AED: channel 'online' or 'trustee_centre'.
export function ejariFee(channel = "online", { on } = {}) {
  return v("ejari.registration_fee", on)[channel].total;
}

// Whether owned property reaches the Golden Visa threshold.
export function goldenVisaEligible(totalValue, { ownShareValue = null, on } = {}) {
  const threshold = v("golden_visa.property_threshold", on);
  const value = ownShareValue === null ? totalValue : ownShareValue;
  return { eligible: value >= threshold, threshold, value_counted: value };
}

// Highest fee a bank may charge to settle a home loan early, in AED.
export function earlySettlementFee(outstanding, { on } = {}) {
  const cap = v("cbuae.early_settlement_fee_cap", on);
  return money(Math.min(outstanding * cap.rate, cap.max_aed));
}
