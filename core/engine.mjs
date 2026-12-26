/**
 * Binova Business Simulator - Unified Zero-Dependency JavaScript Engine (ESM)
 * 100% Mathematical Parity with Python stdlib engines:
 *   - scripts/ssr_and_sweetspot_engine.py
 *   - scripts/unit_economics_monte_carlo.py
 *   - scripts/aipw_ppi_calibrator.py
 *
 * License: Apache-2.0 | Binova Institute (https://binovainstitute.com)
 */

export const REFERENCE_SETS_EN = {
  set1: [
    "It is very unlikely that I would buy this product.",
    "It is rather unlikely that I would buy this product.",
    "I am not sure whether I would buy this product or not.",
    "It is rather likely that I would buy this product.",
    "It is very likely that I would buy this product.",
  ],
  set2: [
    "I would definitely not pay for this service.",
    "I probably would not pay for this service.",
    "I might or might not pay for this service.",
    "I would probably pay for this service.",
    "I would definitely pay for this service.",
  ],
  set3: [
    "No, I have no interest in purchasing this and would skip it.",
    "I doubt I would buy this; I am mostly skeptical.",
    "I am on the fence and might try it, but I am undecided about paying.",
    "This sounds useful and I would likely subscribe to it.",
    "This is an easy yes and I will definitely subscribe.",
  ],
  set4: [
    "Purchase is completely improbable; I do not want this.",
    "Purchase is unlikely because I do not see enough value.",
    "I am indifferent or uncertain about whether to purchase.",
    "Purchase is probable if it works as described.",
    "Purchase is highly probable; I really want to buy it.",
  ],
  set5: [
    "I would pass on this and never subscribe.",
    "I am unlikely to convert to a paid plan.",
    "Maybe I would try it, depends on how it performs.",
    "I would happily pay for this after trying it.",
    "I am very likely to sign up and pay immediately.",
  ],
  set6: [
    "Strongly unlikely to purchase.",
    "Unlikely to purchase.",
    "Neither likely nor unlikely to purchase.",
    "Likely to purchase.",
    "Strongly likely to purchase.",
  ],
};

export const REFERENCE_SETS_ID = {
  set1: [
    "Sangat kecil kemungkinan saya akan membeli produk ini.",
    "Agak kecil kemungkinan saya akan membeli produk ini.",
    "Saya belum yakin apakah akan membeli produk ini atau tidak.",
    "Cukup besar kemungkinan saya akan membeli produk ini.",
    "Sangat besar kemungkinan saya akan membeli produk ini.",
  ],
  set2: [
    "Saya pasti tidak akan membayar untuk layanan ini.",
    "Saya kemungkinan besar tidak akan membayar untuk layanan ini.",
    "Saya mungkin membayar atau mungkin tidak untuk layanan ini.",
    "Saya kemungkinan besar akan membayar untuk layanan ini.",
    "Saya pasti akan membayar untuk layanan ini.",
  ],
  set3: [
    "Tidak, saya tidak tertarik membeli ini dan akan melewatinya.",
    "Saya ragu akan membeli ini; saya masih sangat skeptis.",
    "Saya masih di tengah, mungkin coba dulu tapi belum yakin bayar.",
    "Ini terdengar berguna dan saya kemungkinan akan berlangganan.",
    "Ini keputusan mudah, saya pasti akan langsung berlangganan.",
  ],
  set4: [
    "Pembelian sangat tidak mungkin karena saya tidak butuh ini.",
    "Pembelian kecil kemungkinannya karena nilainya belum terasa.",
    "Saya biasa saja dan masih ragu untuk membeli atau tidak.",
    "Pembelian cukup mungkin jika hasilnya sesuai janji.",
    "Pembelian sangat mungkin karena saya benar-benar ingin beli.",
  ],
  set5: [
    "Saya akan lewatkan ini dan tidak akan pernah langganan.",
    "Kecil kemungkinan saya beralih ke paket berbayar.",
    "Mungkin saya coba gratis dulu, tergantung performanya.",
    "Saya dengan senang hati akan bayar setelah mencobanya.",
    "Sangat mungkin saya langsung daftar dan bayar hari ini.",
  ],
  set6: [
    "Sangat tidak mungkin membeli.",
    "Tidak mungkin membeli.",
    "Ragu-ragu antara membeli atau tidak.",
    "Mungkin membeli.",
    "Sangat mungkin membeli.",
  ],
};

const ID_MARKERS = new Set([
  "saya", "aku", "tidak", "nggak", "gak", "akan", "beli", "membeli",
  "harga", "mahal", "murah", "coba", "langganan", "berlangganan", "produk",
  "layanan", "cocok", "tertarik", "ragu", "pasti", "mungkin", "gratis",
  "bayar", "membayar", "butuh", "kalau", "karena", "untuk", "dengan", "yang",
]);

function roundTo(val, digits = 0) {
  const f = Math.pow(10, digits);
  const r = Math.floor(Math.abs(val) * f + 0.5 + 1e-12) / f;
  return val < 0 && r !== 0 ? -r : r;
}

export function detectLanguage(texts) {
  let idHits = 0;
  let totalTokens = 0;
  for (const t of texts) {
    const tokens = String(t || "").toLowerCase().match(/[a-z]+/g) || [];
    totalTokens += tokens.length;
    for (const tok of tokens) {
      if (ID_MARKERS.has(tok)) idHits += 1;
    }
  }
  if (totalTokens === 0) return "en";
  return idHits / totalTokens >= 0.08 ? "id" : "en";
}

function extractFeatures(text) {
  const clean = String(text || "").toLowerCase().replace(/[^\w\s]/g, " ");
  const words = clean.split(/\s+/).filter(Boolean);
  const feats = new Map();
  const inc = (k) => feats.set(k, (feats.get(k) || 0) + 1);
  for (const n of [1, 2, 3]) {
    for (let i = 0; i <= words.length - n; i += 1) {
      inc("w:" + words.slice(i, i + n).join(" "));
    }
  }
  for (const w of words) {
    const padded = ` ${w} `;
    for (const n of [3, 4, 5]) {
      for (let i = 0; i <= padded.length - n; i += 1) {
        inc("c:" + padded.slice(i, i + n));
      }
    }
  }
  return feats;
}

function buildTfidfVectors(corpus) {
  const nDocs = corpus.length;
  const docFeats = corpus.map(extractFeatures);
  const df = new Map();
  for (const f of docFeats) {
    for (const term of f.keys()) {
      df.set(term, (df.get(term) || 0) + 1);
    }
  }
  const idf = new Map();
  for (const [term, count] of df.entries()) {
    idf.set(term, Math.log((1.0 + nDocs) / (1.0 + count)) + 1.0);
  }
  return docFeats.map((f) => {
    const vec = new Map();
    let normSq = 0.0;
    for (const [term, tf] of f.entries()) {
      const w = (1.0 + Math.log(tf)) * idf.get(term);
      vec.set(term, w);
      normSq += w * w;
    }
    const norm = Math.sqrt(normSq);
    if (norm > 0.0) {
      const inv = 1.0 / norm;
      for (const [t, v] of vec.entries()) vec.set(t, v * inv);
    }
    return vec;
  });
}

function dotSparse(v1, v2) {
  const [a, b] = v1.size <= v2.size ? [v1, v2] : [v2, v1];
  let s = 0.0;
  for (const [k, val] of a.entries()) {
    const bv = b.get(k);
    if (bv !== undefined) s += val * bv;
  }
  return s;
}

export function computeSsr(texts, { lang = "auto", temperature = 1.0, epsilon = 0.0 } = {}) {
  const resolvedLang = lang === "auto" ? detectLanguage(texts) : lang;
  const refSets = resolvedLang === "id" ? REFERENCE_SETS_ID : REFERENCE_SETS_EN;
  const setKeys = Object.keys(refSets);
  const allAnchors = setKeys.flatMap((k) => refSets[k]);
  const corpus = [...texts, ...allAnchors];
  const vectors = buildTfidfVectors(corpus);

  const nResp = texts.length;
  const respVecs = vectors.slice(0, nResp);
  const ancVecsAll = vectors.slice(nResp);
  const nSets = setKeys.length;
  const meanPmfs = Array.from({ length: nResp }, () => [0, 0, 0, 0, 0]);

  let offset = 0;
  for (let sIdx = 0; sIdx < nSets; sIdx += 1) {
    const ancVecs = ancVecsAll.slice(offset, offset + 5);
    offset += 5;
    for (let i = 0; i < nResp; i += 1) {
      const sims = ancVecs.map((av) => dotSparse(respVecs[i], av));
      const minS = Math.min(...sims);
      const shifted = sims.map((s) => s - minS + (s === minS && epsilon > 0 ? epsilon : 0));
      const sSum = shifted.reduce((a, b) => a + b, 0);
      let pmf = sSum > 0 ? shifted.map((x) => x / sSum) : [0.2, 0.2, 0.2, 0.2, 0.2];
      if (temperature !== 1.0) {
        const scaled = pmf.map((p) => Math.pow(Math.max(p, 1e-12), 1.0 / temperature));
        const scSum = scaled.reduce((a, b) => a + b, 0);
        pmf = scaled.map((p) => p / scSum);
      }
      for (let k = 0; k < 5; k += 1) meanPmfs[i][k] += pmf[k] / nSets;
    }
  }
  const expected = meanPmfs.map((pmf) => pmf.reduce((acc, p, idx) => acc + (idx + 1) * p, 0));
  const p45 = meanPmfs.map((pmf) => pmf[3] + pmf[4]);
  return { pmfs: meanPmfs, expected, p45, resolvedLang };
}

function ksSimilarity(pmfA, pmfB) {
  let ca = 0, cb = 0, maxDiff = 0;
  for (let i = 0; i < 5; i += 1) {
    ca += pmfA[i];
    cb += pmfB[i];
    const d = Math.abs(ca - cb);
    if (d > maxDiff) maxDiff = d;
  }
  return 1.0 - maxDiff;
}

function pearsonCorr(xs, ys) {
  const n = xs.length;
  if (n < 2) return 0.0;
  const mx = xs.reduce((a, b) => a + b, 0) / n;
  const my = ys.reduce((a, b) => a + b, 0) / n;
  let num = 0, sx = 0, sy = 0;
  for (let i = 0; i < n; i += 1) {
    const dx = xs[i] - mx;
    const dy = ys[i] - my;
    num += dx * dy;
    sx += dx * dx;
    sy += dy * dy;
  }
  const den = Math.sqrt(sx) * Math.sqrt(sy);
  return den <= 1e-12 ? 0.0 : num / den;
}

export function analyzeSsrSweetSpot(cfg, opts = {}) {
  const lang = opts.lang ?? "auto";
  const discount = Number(opts.intentDiscount ?? cfg.intent_discount ?? 0.35);
  const temperature = Number(opts.temperature ?? 1.0);
  const epsilon = Number(opts.epsilon ?? 0.0);

  const records = cfg.records.map((r) => ({ ...r }));
  const variantsMeta = cfg.variants || { Default: { label: "Default", price: 0 } };
  const defaultV = Object.keys(variantsMeta)[0];
  const texts = records.map((r) => r.text ?? r.response ?? "");
  const { pmfs, expected, p45, resolvedLang } = computeSsr(texts, { lang, temperature, epsilon });

  for (let i = 0; i < records.length; i += 1) {
    records[i].ssr_pmf = pmfs[i].map((x) => roundTo(x, 4));
    records[i].ssr_mean = roundTo(expected[i], 2);
    records[i].ssr_p45 = roundTo(p45[i], 4);
    if (records[i].variant === undefined) records[i].variant = defaultV;
    if (records[i].buy_gate === undefined) records[i].buy_gate = true;
  }

  const variantSummary = {};
  for (const [vKey, meta] of Object.entries(variantsMeta)) {
    const sub = records.map((r, idx) => ({ r, idx })).filter((x) => x.r.variant === vKey);
    if (!sub.length) continue;
    const n = sub.length;
    const price = Number(meta.price || 0);
    const flrs = sub.map((x) => Number(x.r.flr));
    const ssrMeans = sub.map((x) => Number(x.r.ssr_mean));
    const ssrP45s = sub.map((x) => Number(x.r.ssr_p45));

    const flrT2b = flrs.filter((x) => x >= 4).length / n;
    const dualBuy = sub.filter((x) => x.r.flr >= 4 && Boolean(x.r.buy_gate ?? true)).length / n;
    const noBuyOptOut = sub.filter((x) => !Boolean(x.r.buy_gate ?? true)).length / n;
    const calConv = dualBuy * discount;
    const ssrT2b = ssrP45s.reduce((a, b) => a + b, 0) / n;

    const flrPmf = [1, 2, 3, 4, 5].map((k) => flrs.filter((x) => Math.round(x) === k).length / n);
    const subPmf = [0, 1, 2, 3, 4].map((k) => sub.reduce((a, x) => a + pmfs[x.idx][k], 0) / n);

    const pri = sub.filter((x) => Boolean(x.r.priority_segment ?? true));
    const non = sub.filter((x) => !Boolean(x.r.priority_segment ?? true));
    const priFlr = pri.length ? pri.filter((x) => x.r.flr >= 4).length / pri.length : flrT2b;
    const nonFlr = non.length ? non.filter((x) => x.r.flr >= 4).length / non.length : flrT2b;
    const priDual = pri.length
      ? pri.filter((x) => x.r.flr >= 4 && Boolean(x.r.buy_gate ?? true)).length / pri.length
      : dualBuy;
    const nonDual = non.length
      ? non.filter((x) => x.r.flr >= 4 && Boolean(x.r.buy_gate ?? true)).length / non.length
      : dualBuy;

    variantSummary[vKey] = {
      n,
      price,
      lang_used: resolvedLang,
      intent_discount_applied: roundTo(discount, 4),
      flr_mean: roundTo(flrs.reduce((a, b) => a + b, 0) / n, 2),
      flr_t2b_pct: roundTo(flrT2b * 100, 1),
      dual_response_buy_pct: roundTo(dualBuy * 100, 1),
      no_buy_opt_out_pct: roundTo(noBuyOptOut * 100, 1),
      calibrated_conv_pct: roundTo(calConv * 100, 2),
      ssr_mean: roundTo(ssrMeans.reduce((a, b) => a + b, 0) / n, 2),
      ssr_t2b_pct: roundTo(ssrT2b * 100, 1),
      ks_similarity_flr_vs_ssr: roundTo(ksSimilarity(flrPmf, subPmf), 3),
      pearson_flr_vs_ssr: roundTo(pearsonCorr(flrs, ssrMeans), 3),
      exp_rev_100_raw: roundTo(flrT2b * 100 * price, 2),
      exp_rev_100_dual: roundTo(dualBuy * 100 * price, 2),
      exp_rev_100_calibrated: roundTo(calConv * 100 * price, 2),
      priority_flr_t2b_pct: roundTo(priFlr * 100, 1),
      non_priority_flr_t2b_pct: roundTo(nonFlr * 100, 1),
      priority_dual_buy_pct: roundTo(priDual * 100, 1),
      non_priority_dual_buy_pct: roundTo(nonDual * 100, 1),
      priority_exp_rev_100_calibrated: roundTo(priDual * discount * 100 * price, 2),
    };
  }

  return {
    meta: { lang_resolved: resolvedLang, intent_discount: roundTo(discount, 4), n_records: records.length },
    variants: variantSummary,
    records,
  };
}

// =========================================================================
// 2. Correlated Unit Economics Monte Carlo & Tornado Engine
// =========================================================================

export class Mulberry32 {
  constructor(seed = 42) {
    this.state = seed >>> 0;
  }
  next() {
    this.state = (this.state + 0x6d2b79f5) >>> 0;
    let t = this.state;
    t = Math.imul(t ^ (t >>> 15), t | 1) >>> 0;
    t = (t ^ ((t + Math.imul(t ^ (t >>> 7), t | 61)) >>> 0)) >>> 0;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296.0;
  }
}

function erfApprox(x) {
  const sign = x >= 0 ? 1 : -1;
  const ax = Math.abs(x);
  const t = 1.0 / (1.0 + 0.3275911 * ax);
  const y = 1.0 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-ax * ax);
  return sign * y;
}

function normCdf(z) {
  return 0.5 * (1.0 + erfApprox(z / Math.SQRT2));
}

function invTriangular(u, spec) {
  let low = Number(spec.low), mode = Number(spec.mode), high = Number(spec.high);
  if (low === high) return mode;
  if (low > high) [low, high] = [high, low];
  mode = Math.min(Math.max(mode, low), high);
  const fc = (mode - low) / (high - low);
  if (u < fc) return low + Math.sqrt(Math.max(u * (high - low) * (mode - low), 0));
  return high - Math.sqrt(Math.max((1 - u) * (high - low) * (high - mode), 0));
}

function percentile(sortedArr, p) {
  const n = sortedArr.length;
  if (!n) return 0;
  if (n === 1) return sortedArr[0];
  const pos = (p / 100) * (n - 1);
  const lo = Math.floor(pos);
  const hi = Math.min(lo + 1, n - 1);
  return sortedArr[lo] + (pos - lo) * (sortedArr[hi] - sortedArr[lo]);
}

function pctSummary(arr) {
  const s = [...arr].sort((a, b) => a - b);
  const meanVal = s.reduce((a, b) => a + b, 0) / s.length;
  return {
    p10: roundTo(percentile(s, 10), 2),
    p50: roundTo(percentile(s, 50), 2),
    p90: roundTo(percentile(s, 90), 2),
    mean: roundTo(meanVal, 2),
  };
}

function computeSingleUE(conv, cac, gm, v4, price, leads, fixedCost, isRecurring, receivablesDays, costOfCapital) {
  const customers = leads * Math.max(conv, 0);
  const unitGp = price * Math.max(gm, 0);
  const ltv = isRecurring ? unitGp / Math.max(v4, 0.005) : unitGp * Math.max(v4, 1.0);
  const paybackMo = cac / Math.max(unitGp, 1e-6);
  const ltvCac = ltv / Math.max(cac, 1e-6);
  const wcTied = customers * price * (Math.max(receivablesDays, 0) / 30.0);
  const wcDrag = wcTied * (Math.max(costOfCapital, 0) / 12.0);
  const netProfit = customers * (ltv - cac) - fixedCost - wcDrag;
  return { netProfit, ltvCac, paybackMo, ltv, wcTied };
}

function resolveFourthDist(dists, isRecurring) {
  if (isRecurring) return ["monthly_churn", dists.monthly_churn, "Monthly Churn Rate"];
  if (dists.annual_repeat_orders) return ["annual_repeat_orders", dists.annual_repeat_orders, "Annual Repeat Orders"];
  const c = dists.monthly_churn;
  return [
    "annual_repeat_orders",
    {
      low: roundTo(1 + Math.max(1 - Number(c.high), 0), 4),
      mode: roundTo(1 + Math.max(1 - Number(c.mode), 0), 4),
      high: roundTo(1 + Math.max(1 - Number(c.low), 0), 4),
    },
    "Annual Repeat Orders",
  ];
}

export function simulateUnitEconomics(cfg) {
  const n = Number(cfg.n_trials ?? 10000);
  const seed = Number(cfg.seed ?? 42);
  const rng = new Mulberry32(seed);
  const dists = cfg.distributions;
  const price = Number(cfg.price);
  const leads = Number(cfg.leads_per_month ?? 500);
  const fixedCost = Number(cfg.fixed_monthly_cost ?? 0);
  const isRecurring = Boolean(cfg.is_recurring ?? true);
  const rho = Math.max(-0.95, Math.min(0.95, Number(cfg.conv_cac_corr ?? -0.55)));
  const receivablesDays = Number(cfg.receivables_days ?? 0);
  const costOfCapital = Number(cfg.annual_cost_of_capital ?? 0.12);

  const [k4, d4, lbl4] = resolveFourthDist(dists, isRecurring);
  const rhoComp = Math.sqrt(Math.max(1 - rho * rho, 0));

  const netProfits = [];
  const ltvCacs = [];
  const paybacks = [];
  const ltvs = [];
  const wcList = [];

  for (let i = 0; i < n; i += 1) {
    const u1 = Math.max(rng.next(), 1e-12);
    const u2 = rng.next();
    const r = Math.sqrt(-2.0 * Math.log(u1));
    const theta = 2.0 * Math.PI * u2;
    const z1 = r * Math.cos(theta);
    const zInd = r * Math.sin(theta);
    const z2 = rho * z1 + rhoComp * zInd;

    const conv = invTriangular(normCdf(z1), dists.conversion_rate);
    const cac = invTriangular(normCdf(z2), dists.cac);
    const gm = invTriangular(rng.next(), dists.gross_margin);
    const v4 = invTriangular(rng.next(), d4);

    const res = computeSingleUE(conv, cac, gm, v4, price, leads, fixedCost, isRecurring, receivablesDays, costOfCapital);
    netProfits.push(res.netProfit);
    ltvCacs.push(res.ltvCac);
    paybacks.push(res.paybackMo);
    ltvs.push(res.ltv);
    wcList.push(res.wcTied);
  }

  const active = {
    conversion_rate: dists.conversion_rate,
    cac: dists.cac,
    gross_margin: dists.gross_margin,
    [k4]: d4,
  };
  const labels = {
    conversion_rate: "Conversion Rate",
    cac: "Customer Acquisition Cost (CAC)",
    gross_margin: "Gross Margin %",
    [k4]: lbl4,
  };
  const base = Object.fromEntries(Object.entries(active).map(([k, v]) => [k, Number(v.mode)]));
  const baseProfit = computeSingleUE(base.conversion_rate, base.cac, base.gross_margin, base[k4], price, leads, fixedCost, isRecurring, receivablesDays, costOfCapital).netProfit;

  const tornado = Object.entries(active).map(([k, spec]) => {
    const lo = { ...base, [k]: Number(spec.low) };
    const hi = { ...base, [k]: Number(spec.high) };
    const pLo = computeSingleUE(lo.conversion_rate, lo.cac, lo.gross_margin, lo[k4], price, leads, fixedCost, isRecurring, receivablesDays, costOfCapital).netProfit;
    const pHi = computeSingleUE(hi.conversion_rate, hi.cac, hi.gross_margin, hi[k4], price, leads, fixedCost, isRecurring, receivablesDays, costOfCapital).netProfit;
    return {
      variable: k,
      label: labels[k],
      profit_at_low: roundTo(pLo, 2),
      profit_at_high: roundTo(pHi, 2),
      swing: roundTo(Math.abs(pHi - pLo), 2),
    };
  }).sort((a, b) => b.swing - a.swing);

  return {
    n_trials: n,
    seed,
    is_recurring: isRecurring,
    conv_cac_corr: roundTo(rho, 3),
    receivables_days: receivablesDays,
    prob_break_even_pct: roundTo((netProfits.filter((x) => x > 0).length / n) * 100, 1),
    prob_ltv_cac_ge_3_pct: roundTo((ltvCacs.filter((x) => x >= 3.0).length / n) * 100, 1),
    base_deterministic_profit: roundTo(baseProfit, 2),
    net_profit: pctSummary(netProfits),
    ltv: pctSummary(ltvs),
    ltv_cac: pctSummary(ltvCacs),
    payback_months: pctSummary(paybacks),
    working_capital_tied: receivablesDays > 0 ? pctSummary(wcList) : null,
    top_risk_driver: tornado.length ? tornado[0].label : null,
    tornado,
  };
}

// =========================================================================
// 3. Prediction-Powered Inference (PPI++) & Concept Shift Calibrator
// =========================================================================

export function normPpf(p) {
  if (p <= 0 || p >= 1) throw new Error("Probability p must be strictly between 0 and 1.");
  const a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239];
  const b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572];
  const c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
  const d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416];
  const plow = 0.02425;
  const phigh = 1 - plow;
  if (p < plow) {
    const q = Math.sqrt(-2 * Math.log(p));
    return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) /
      ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
  }
  if (p > phigh) {
    const q = Math.sqrt(-2 * Math.log(1 - p));
    return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) /
      ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1);
  }
  const q = p - 0.5;
  const r = q * q;
  return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q /
    (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
}

const arrMean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
const arrVar = (a) => {
  if (a.length < 2) return 0;
  const m = arrMean(a);
  return a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1);
};
const arrCov = (x, y) => {
  if (x.length < 2) return 0;
  const mx = arrMean(x), my = arrMean(y);
  let s = 0;
  for (let i = 0; i < x.length; i += 1) s += (x[i] - mx) * (y[i] - my);
  return s / (x.length - 1);
};

export function calibratePpi(yCal, yhatCal, yhatUnlabeled, { alpha = 0.05, shiftThreshold = null } = {}) {
  const yc = yCal.map(Number);
  const yhc = yhatCal.map(Number);
  const yhu = yhatUnlabeled.map(Number);
  const n = yc.length;
  const N = yhu.length;
  if (n !== yhc.length) throw new Error("Y_human_cal and Yhat_llm_cal must have equal length.");
  if (n < 5 || N < 5) throw new Error("Need at least 5 calibration samples and 5 synthetic samples.");
  if (!(alpha > 0 && alpha < 1)) throw new Error("alpha must be strictly between 0 and 1.");

  const cov = arrCov(yc, yhc);
  const varYh = arrVar(yhc);
  const lam = varYh > 1e-12 ? Math.max(0, Math.min(1, cov / ((1 + n / N) * varYh))) : 0;

  const rects = yc.map((y, i) => y - lam * yhc[i]);
  const thetaPpi = lam * arrMean(yhu) + arrMean(rects);
  const se = Math.sqrt(Math.max(arrVar(rects) / n + (lam ** 2) * arrVar(yhu) / N, 0));
  const z = normPpf(1 - alpha / 2);

  const naiveLlm = arrMean(yhu);
  const humanOnly = arrMean(yc);
  const humanSe = Math.sqrt(arrVar(yc) / n);

  const biasDelta = arrMean(yc.map((y, i) => y - yhc[i]));
  const maxVal = Math.max(...yc, ...yhc, ...yhu);
  const scaleType = maxVal > 1.5 ? "likert_1_5" : "binary_0_1";
  const effThreshold = shiftThreshold !== null ? Number(shiftThreshold) : (scaleType === "likert_1_5" ? 0.60 : 0.15);
  const conceptShiftDetected = Math.abs(biasDelta) > effThreshold;

  let decisionRule = "TRUST_AND_CALIBRATE_PPI";
  if (conceptShiftDetected && lam < 0.25) decisionRule = "ABANDON_SYNTHETIC_SEVERE_SHIFT";
  else if (conceptShiftDetected) decisionRule = "CORRECT_WITH_PPI_SHIFT_WARNING";

  const varRed = humanSe > 1e-12 ? (1 - (se ** 2) / Math.max(humanSe ** 2, 1e-12)) * 100 : 0;

  return {
    n_human_calibration: n,
    N_synthetic_unlabeled: N,
    alpha,
    z_critical: roundTo(z, 6),
    scale_detected: scaleType,
    optimal_lambda: roundTo(lam, 3),
    naive_llm_mean: roundTo(naiveLlm, 4),
    human_only_mean: roundTo(humanOnly, 4),
    human_only_se: roundTo(humanSe, 4),
    bias_delta: roundTo(biasDelta, 4),
    shift_threshold: roundTo(effThreshold, 4),
    concept_shift_detected: conceptShiftDetected,
    decision_rule: decisionRule,
    calibrated_ppi_mean: roundTo(thetaPpi, 4),
    calibrated_ppi_se: roundTo(se, 4),
    ci_level_pct: roundTo((1 - alpha) * 100, 1),
    ci_bounds: [roundTo(thetaPpi - z * se, 4), roundTo(thetaPpi + z * se, 4)],
    variance_reduction_pct: roundTo(varRed, 1),
  };
}
