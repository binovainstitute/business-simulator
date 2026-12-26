import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { analyzeSsrSweetSpot, simulateUnitEconomics, calibratePpi } from "../core/engine.mjs";

const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "binova-bsim-"));

function runPy(scriptName, args) {
  const scriptPath = path.resolve("scripts", scriptName);
  const out = execFileSync("python3", [scriptPath, ...args], { encoding: "utf-8" });
  return JSON.parse(out);
}

test("1. Bilingual ID SSR + Dual-Response None + Morwitz parity (Python vs Node.js)", () => {
  const cfg = {
    title: "KasirUMKM Pro",
    currency_symbol: "Rp",
    currency_divisor: 1000000,
    currency_unit_label: "Juta IDR",
    intent_discount: 0.30,
    variants: {
      A_Base: { label: "A: Dasar Rp99k", price: 99000 },
      B_Mid: { label: "B: Pro Rp199k", price: 199000 },
    },
    records: [
      { id: 1, income_tier: "UMKM Tumbuh", priority_segment: true, variant: "A_Base", flr: 5, buy_gate: true, text: "Saya pasti akan langsung berlangganan produk ini karena membantu stok." },
      { id: 2, income_tier: "UMKM Tumbuh", priority_segment: true, variant: "A_Base", flr: 4, buy_gate: false, text: "Produk ini terdengar bagus, tapi bulan ini anggaran kas saya ketat jadi belum bayar." },
      { id: 3, income_tier: "Mikro", priority_segment: false, variant: "A_Base", flr: 2, buy_gate: false, text: "Saya ragu akan membeli layanan ini, harga terasa mahal dibanding buku catatan gratis." },
      { id: 4, income_tier: "UMKM Tumbuh", priority_segment: true, variant: "B_Mid", flr: 5, buy_gate: true, text: "Ini keputusan mudah, saya pasti akan membayar paket Pro karena langsung beres." },
      { id: 5, income_tier: "UMKM Tumbuh", priority_segment: true, variant: "B_Mid", flr: 4, buy_gate: true, text: "Cukup besar kemungkinan saya akan membeli layanan ini setelah coba." },
      { id: 6, income_tier: "Mikro", priority_segment: false, variant: "B_Mid", flr: 1, buy_gate: false, text: "Tidak, saya tidak tertarik membeli ini dan pasti akan melewatinya." },
    ],
  };

  const inFile = path.join(tmpDir, "ssr_in.json");
  const outFile = path.join(tmpDir, "ssr_out.json");
  const svgFile = path.join(tmpDir, "ssr_chart.svg");
  fs.writeFileSync(inFile, JSON.stringify(cfg));

  const pyRes = runPy("ssr_and_sweetspot_engine.py", ["--input", inFile, "--output", outFile, "--lang", "auto", "--chart", svgFile]);
  const jsRes = analyzeSsrSweetSpot(cfg, { lang: "auto" }).variants;

  assert.equal(pyRes.A_Base.lang_used, "id");
  assert.equal(jsRes.A_Base.lang_used, "id");
  assert.equal(pyRes.A_Base.dual_response_buy_pct, 33.3);
  assert.equal(pyRes.A_Base.no_buy_opt_out_pct, 66.7);
  assert.equal(pyRes.A_Base.calibrated_conv_pct, 10.0);
  assert.deepEqual(pyRes, jsRes);
  assert.ok(fs.existsSync(svgFile) && fs.readFileSync(svgFile, "utf-8").includes("<svg"));
});

test("2. Correlated Monte Carlo (Gaussian Copula + B2B Receivables) exact parity", () => {
  const cfg = {
    title: "B2B SaaS Enterprise",
    currency_symbol: "Rp",
    currency_divisor: 1000000,
    currency_unit_label: "Juta IDR",
    n_trials: 4000,
    seed: 123,
    leads_per_month: 200,
    fixed_monthly_cost: 25000000,
    price: 2500000,
    is_recurring: true,
    conv_cac_corr: -0.55,
    receivables_days: 60,
    annual_cost_of_capital: 0.12,
    distributions: {
      conversion_rate: { low: 0.02, mode: 0.05, high: 0.09 },
      cac: { low: 1200000, mode: 2200000, high: 4000000 },
      gross_margin: { low: 0.72, mode: 0.80, high: 0.88 },
      monthly_churn: { low: 0.02, mode: 0.05, high: 0.10 },
    },
  };

  const inFile = path.join(tmpDir, "mc_in.json");
  const outFile = path.join(tmpDir, "mc_out.json");
  const svgFile = path.join(tmpDir, "mc_chart.svg");
  fs.writeFileSync(inFile, JSON.stringify(cfg));

  const pyRes = runPy("unit_economics_monte_carlo.py", ["--input", inFile, "--output", outFile, "--chart", svgFile]);
  const jsRes = simulateUnitEconomics(cfg);

  assert.equal(pyRes.conv_cac_corr, -0.55);
  assert.equal(pyRes.receivables_days, 60);
  assert.ok(pyRes.working_capital_tied && pyRes.working_capital_tied.p50 > 0);
  assert.ok(Math.abs(pyRes.net_profit.p50 - jsRes.net_profit.p50) / Math.abs(pyRes.net_profit.p50) < 1e-5);
  assert.ok(Math.abs(pyRes.net_profit.p10 - jsRes.net_profit.p10) / Math.abs(pyRes.net_profit.p10) < 1e-5);
  assert.equal(pyRes.prob_break_even_pct, jsRes.prob_break_even_pct);
  assert.equal(pyRes.top_risk_driver, jsRes.top_risk_driver);
  assert.ok(fs.existsSync(svgFile) && fs.readFileSync(svgFile, "utf-8").includes("<svg"));
});

test("3. Non-recurring annual_repeat_orders model parity", () => {
  const cfg = {
    title: "Consumer FMCG Pack",
    n_trials: 2000,
    seed: 7,
    leads_per_month: 1000,
    fixed_monthly_cost: 5000000,
    price: 150000,
    is_recurring: false,
    conv_cac_corr: -0.4,
    distributions: {
      conversion_rate: { low: 0.03, mode: 0.06, high: 0.10 },
      cac: { low: 35000, mode: 55000, high: 90000 },
      gross_margin: { low: 0.45, mode: 0.55, high: 0.65 },
      annual_repeat_orders: { low: 1.2, mode: 2.2, high: 3.5 },
    },
  };
  const inFile = path.join(tmpDir, "mc_nr.json");
  const outFile = path.join(tmpDir, "mc_nr_out.json");
  fs.writeFileSync(inFile, JSON.stringify(cfg));
  const pyRes = runPy("unit_economics_monte_carlo.py", ["--input", inFile, "--output", outFile]);
  const jsRes = simulateUnitEconomics(cfg);
  assert.equal(pyRes.is_recurring, false);
  assert.ok(Math.abs(pyRes.ltv.p50 - jsRes.ltv.p50) < 1.0);
});

test("4. PPI++ Calibrator exact alpha CI & automatic Concept Shift detection parity", () => {
  const data = {
    Y_human_cal: [0, 1, 0, 0, 1, 0, 0, 1, 0, 0],
    Yhat_llm_cal: [0.6, 0.8, 0.7, 0.5, 0.9, 0.6, 0.5, 0.8, 0.6, 0.7],
    Yhat_llm_unlabeled: [0.7, 0.6, 0.8, 0.5, 0.7, 0.6, 0.9, 0.5, 0.6, 0.7, 0.8, 0.6],
  };
  const inFile = path.join(tmpDir, "ppi_in.json");
  fs.writeFileSync(inFile, JSON.stringify(data));

  const py90 = runPy("aipw_ppi_calibrator.py", ["--input", inFile, "--alpha", "0.10"]);
  const js90 = calibratePpi(data.Y_human_cal, data.Yhat_llm_cal, data.Yhat_llm_unlabeled, { alpha: 0.10 });

  assert.equal(py90.concept_shift_detected, true);
  assert.equal(py90.ci_level_pct, 90.0);
  assert.ok(Math.abs(py90.z_critical - 1.644854) < 0.0001);
  assert.deepEqual(py90, js90);
});

test("5. English USD SaaS SSR + half-up tie-breaker rounding exact parity (Python vs Node.js)", () => {
  const cfg = {
    title: "PulseOps Cloud SaaS - US/EU 4-Tier Pricing Test",
    currency_symbol: "$",
    currency_divisor: 1,
    currency_unit_label: "USD",
    intent_discount: 0.35,
    variants: {
      A_Starter: { label: "A: Starter $19", price: 19 },
      B_Growth: { label: "B: Growth $49", price: 49 },
      C_Pro: { label: "C: Pro $99", price: 99 },
      D_Enterprise: { label: "D: Enterprise $199", price: 199 },
    },
    records: [
      { id: 1, income_tier: "Mid-Market", priority_segment: true, variant: "A_Starter", flr: 4, buy_gate: true, text: "At $19 per month this is very affordable and I would definitely buy it right away for my team." },
      { id: 2, income_tier: "SMB", priority_segment: false, variant: "A_Starter", flr: 2, buy_gate: false, text: "Too basic for our needs, I probably wouldn't subscribe even at this low price." },
      { id: 3, income_tier: "Mid-Market", priority_segment: true, variant: "B_Growth", flr: 5, buy_gate: true, text: "Worth every penny at $49/mo, strong ROI and clear value. I will definitely purchase this." },
      { id: 4, income_tier: "Mid-Market", priority_segment: true, variant: "B_Growth", flr: 4, buy_gate: true, text: "Looks solid and reasonable, I am likely to buy it next quarter." },
      { id: 5, income_tier: "SMB", priority_segment: false, variant: "C_Pro", flr: 3, buy_gate: false, text: "A bit expensive for a small team, maybe I would consider it if budget opens up." },
      { id: 6, income_tier: "Mid-Market", priority_segment: true, variant: "C_Pro", flr: 4, buy_gate: true, text: "Good enterprise features, I would probably buy it after a pilot." },
      { id: 7, income_tier: "SMB", priority_segment: false, variant: "D_Enterprise", flr: 1, buy_gate: false, text: "Way too expensive and overpriced, definitely would not buy this tier." },
      { id: 8, income_tier: "Mid-Market", priority_segment: true, variant: "D_Enterprise", flr: 2, buy_gate: false, text: "Not worth $199/mo right now, I will definitely skip it." },
    ],
  };

  const inFile = path.join(tmpDir, "ssr_usd_in.json");
  const outFile = path.join(tmpDir, "ssr_usd_out.json");
  fs.writeFileSync(inFile, JSON.stringify(cfg));

  const pyRes = runPy("ssr_and_sweetspot_engine.py", ["--input", inFile, "--output", outFile, "--lang", "auto"]);
  const jsRes = analyzeSsrSweetSpot(cfg, { lang: "auto" }).variants;

  assert.equal(pyRes.B_Growth.lang_used, "en");
  assert.equal(jsRes.B_Growth.lang_used, "en");
  assert.deepEqual(pyRes, jsRes);
});
