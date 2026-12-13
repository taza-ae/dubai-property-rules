// Runs tests/vectors.json against the JavaScript library: node --test js/
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import * as dpr from "./index.js";

const vectors = JSON.parse(readFileSync(new URL("../tests/vectors.json", import.meta.url), "utf8"));
const camel = (s) => s.replace(/_([a-z])/g, (_, c) => c.toUpperCase());

for (const [i, c] of vectors.cases.entries()) {
  test(`${i} ${c.fn}(${JSON.stringify(c.args)}) ${JSON.stringify(c.kwargs || {})}`, () => {
    const opts = { on: vectors.on };
    for (const [k, v] of Object.entries(c.kwargs || {})) opts[camel(k)] = v;
    const fn = dpr[camel(c.fn)];
    const got = fn(...c.args, opts);
    if (c.expect !== null && typeof c.expect === "object") {
      for (const [k, v] of Object.entries(c.expect)) assert.equal(got[k], v, c.why);
    } else {
      assert.equal(got, c.expect, c.why);
    }
  });
}

test("lines add up to the total", () => {
  const r = dpr.purchaseCosts(1500000, { loan: 1200000, on: vectors.on });
  assert.equal(Math.round(r.lines.reduce((s, l) => s + l.amount, 0) * 100) / 100, r.total);
});

test("rule versions", () => {
  assert.equal(dpr.rule("cbuae.ltv", "2019-01-01").effective_to, "2020-04-07");
  assert.equal(dpr.rule("cbuae.ltv", "2026-12-13").effective_to, null);
  assert.throws(() => dpr.rule("cbuae.ltv", "2012-01-01"));
});
