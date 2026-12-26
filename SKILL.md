---
name: business-simulator
description: Open-source 6-stage Business Simulator and synthetic customer audit engine combining live market grounding, 3-tier Depth Router (Express/Standard/Boardroom), Multi-Agent Focus Groups, bilingual EN/ID Semantic Similarity Rating (SSR) and Free-Text Likert Rating (FLR), Dual-Response None conjoint with Morwitz intent discounting, 10,000-trial correlated Unit Economics Monte Carlo with Tornado SVG charts, conditional B2B DMU/Game Theory/Retention dynamics, Multi-Turn Closing dialogues, and PPI++ human calibration with automatic Concept Shift detection. Zero external dependencies (Python stdlib + Node.js verified parity). Use for business simulation, business review, pricing and persona sweet-spot optimization, WTP modeling, Monte Carlo unit economics stress-tests, simulasi bisnis, uji harga, validasi ide bisnis, or cek kelayakan bisnis.
---
# Binova Business Simulator

An open-source, zero-dependency 6-stage business simulation and audit engine by **Binova Institute** (PT Inovasi Berdampak Besar) to stress-test **Problem-Solution Fit**, **Product-Market Fit**, **Business Model Fit (Pricing, Packaging, Unit Economics)**, and **Funnel Closing** for both 0-to-1 ideas and existing businesses.

All deterministic statistical engines run on **100% Python Standard Library** and **Node.js ESM (`core/engine.mjs`)** with verified parity and pure **SVG chart** outputs (zero external packages required).

## Mode, Track & Depth Router (Run First)

Before simulating, load `references/execution_router_and_nocode.md` to select:

- **Execution Mode:** Choose **Mode A (Full Engine Mode)** when Python or Node.js execution is available and statistical SVG charts are desired, or **Mode B (Structured No-Code Reasoning)** for rapid audits or chat-only environments (`SKILL-chat.md`).
- **Depth Tier:** Choose **Express (10 personas, Mode B)** for a fast 2-minute concept screen, **Standard Pro (25 personas, Mode A)** for full 6-stage simulation + 2 SVG charts (default), or **Boardroom Deep Dive (25 personas, Mode A + Exportable HTML/PDF Report or Spreadsheet Model)** for investment or executive committee decisions.
- **Case Track:** Choose **Track 1 (0-to-1 New Idea)** with stricter Morwitz intent-to-action discounts (`0.20x-0.35x` cold, `0.35x-0.55x` warm), or **Track 2 (Existing Business Review)** anchored first in actual CRM, conversion, CAC, and churn data (`0.55x-0.75x`).
- **Binova Ecosystem Handoff:** If the user supplies outputs from `@financial-review-expert` (audited trailing financials) or `@financial-decision-expert` (5-gate capital test), ingest all verified numbers directly as `[DATA RIIL]` in Stage 0. Conversely, Stage 3.5 Monte Carlo outputs (P10/P50/P90, CAC, payback, working capital) hand off cleanly into `@financial-decision-expert` for 5-gate capital approval.
- **Active Modules:** Load `references/advanced_dynamics_modules.md` only when triggered (B2B Buying Committee DMU, Competitive Counter-Move, Month 1-12 Retention/Churn, or Channel-Model Fit).

## Bundled Resources

Load these bundled files on demand during execution:

- `references/execution_router_and_nocode.md`: Execution mode router (Engine vs. No-Code), 3-tier Depth Router, Stage 0 Approval Gate, Track 1 vs. Track 2 routing, and exact no-code formulas.
- `references/live_market_and_forecasts.md`: Stage 0 Nowcast + Tier 1-3 institutional forecast protocol, Reference Class base rates, anti-hype filter, and World-State Injection.
- `references/market_priors_id_sea.md`: Indonesia/SEA B2C, UMKM, and B2B behavioral priors (apply ONLY when simulating Indonesia/SEA markets), Dual-Response None rules, Morwitz intent-to-action discounts, and Red-Team protocol.
- `references/advanced_dynamics_modules.md`: Conditional modules for B2B Buying Committee (DMU), Competitive Counter-Move, Post-Purchase Churn (Month 1-12 + BG/NBD), and Channel-Model Fit.
- `references/decision_memo_and_rubrics.md`: Executive Decision Memo format, Epistemic Tagging (`[DATA RIIL]`, `[ESTIMASI SINTETIS]`, `[ASUMSI]`), Go/Pivot/Kill rubrics, Pre-Mortem, and 14-30 day field experiment plan.
- `references/papers_and_repos.md`: Verified academic benchmarks, peer-reviewed papers, and optional external open-source repositories.
- `references/ssr_anchors_and_prompts.md`: Exact 6 SSR reference anchor sets and stage prompt templates.
- `references/calibration_and_guardrails.md`: Statistical failure modes (covariate vs. concept shift), subgroup rules, and PPI++/AIPW thresholds.
- `scripts/ssr_and_sweetspot_engine.py`: Zero-dependency Python engine for bilingual (`--lang auto|id|en`) Semantic Similarity Rating (Eq. 7-9), Dual-Response None (`buy_gate`) + Morwitz (`--intent-discount`) calibrated conversion & revenue, KS similarity, Pearson correlation, Persona Sweet-Spot Heatmap, and 4-panel SVG chart (`--chart out.svg`).
- `scripts/unit_economics_monte_carlo.py`: Zero-dependency Python engine for 10,000-trial correlated Monte Carlo Unit Economics (Gaussian Copula `conv_cac_corr` default `-0.55`, recurring & explicit `annual_repeat_orders` non-recurring models, optional B2B `receivables_days` working capital drag, P10/P50/P90 Net Profit, Break-Even Probability, LTV:CAC, Payback) and 2-panel SVG Risk + Tornado chart (`--chart out.svg`).
- `scripts/aipw_ppi_calibrator.py`: Zero-dependency Python engine for PPI++ de-biasing with exact Acklam normal inverse CDF for any `--alpha` and automatic Concept Shift detection (`concept_shift_detected` + `decision_rule`).

## Non-Negotiable Methodological Rules

1. **Ground the world before building personas:** Always run Stage 0 live competitor pricing, real Voice-of-Customer (VoC) pains, and Reference Class base rates first. Never simulate inside a frozen world-state.
2. **Isolate geography and priors cleanly:** Ground every persona in local currency, income/budget tier, city tier, current free/manual workaround, and switching cost. Apply `references/market_priors_id_sea.md` ONLY for Indonesia/SEA markets; never leak Indonesian payment/tax rules (e.g., QRIS, NPWP, PKP) into non-Indonesian USD/EUR/global simulations.
3. **Enforce anti-fan bias and Dual-Response None:** Include budget-tight buyers, incumbent-happy skeptics, and friction-averse users. In Stage 3 conjoint, always separate variant preference from a budget-constrained No-Buy gate (`buy_gate: true/false`).
4. **Words first, score later (Language-Matched SSR):** Generate unfiltered 1-2 sentence free-text reactions first, then score FLR (1-5) and language-matched SSR (`--lang auto|id|en`) strictly from the text.
5. **Compare variants within-subject and discount intent:** Test 4 Offer x Pricing variants on the exact same persona panel, pass `buy_gate` and `intent_discount` (Morwitz) into the engine, and optimize for calibrated Unit Economics, not raw stated interest.
6. **Tag every number epistemically:** Label every figure in the final memo as `[DATA RIIL]`, `[ESTIMASI SINTETIS]`, or `[ASUMSI]`. Never present synthetic intent as a literal sales forecast.
7. **Match the user's language:** Respond in the user's input language (Bahasa Indonesia or English) while keeping statistical labels crisp and auditable.

## 6-Stage Simulation Workflow

### Stage 0: Intake, Live Market Nowcast, Credible Forecasts & Approval Gate

- Load `references/live_market_and_forecasts.md` (plus `references/market_priors_id_sea.md` if Indonesia/SEA).
- Inspect any user-attached real waitlist, CRM, analytics, or `@financial-review-expert` / `@financial-decision-expert` outputs first (`[DATA RIIL]`). If core offer details, target market/currency, or fixed constraints are missing, ask at most 3 concise questions before simulating.
- Run live market grounding: 3-5 active competitors + free incumbent, real VoC frustrations, Tier 1-3 institutional 1-5 year signals with contrarian headwinds, and Reference Class base rates (conversion, CAC, margin, churn/repeat).
- Build a 5-line **World-State Brief** and stratified persona panel (10 personas for Express, 25 personas for Standard Pro / Boardroom) across 3 local income/budget tiers, age spread, priority vs. non-priority readiness, and explicit current workarounds.
- **Stage 0 Approval Gate (Standard Pro & Boardroom):** Unless the user explicitly says "langsung jalan penuh / run end-to-end", pause briefly after presenting the 5-line World-State Brief, competitor pricing anchor, and key `[ASUMSI]` cost/price inputs so the user can confirm or adjust before running the 100-evaluation conjoint and Monte Carlo stages.

### Stage 1: Problem-Solution Fit (Multi-Agent Focus Group)

- Load `references/ssr_anchors_and_prompts.md` for the 5-persona focus-group structure.
- Inject the Stage 0 World-State Brief and simulate a 5-persona debate before showing pricing.
- Extract the **Top 3 workflow pains** and **Top 3 adoption blockers** to design Stage 3 variants.

### Stage 2: Product-Market Fit (Hybrid FLR + Bilingual SSR)

- Run all personas through the baseline offer and funnel: generate unfiltered 1-2 sentence reactions first, then score FLR (1-5) strictly from the text.
- In Mode A, run `scripts/ssr_and_sweetspot_engine.py --lang auto` for 6-anchor bilingual SSR PMFs, KS similarity, and Pearson correlation. In Mode B, compute structured FLR Top-2-Box and discounted buy intent per `references/execution_router_and_nocode.md`.
- Output the customer table, Top 3 "No" reasons with verbatim quotes, and the #1 highest-leverage fix for 2s and 3s.

### Stage 3: Business Model Fit (Dual-Response Conjoint & Calibrated Sweet Spot)

- Design **4 Offer x Pricing variants** holding fixed technical constraints constant:
  - **Variant A (Baseline):** Current offer and price.
  - **Variant B (Friction Fix):** Same price as A, fixing the #1 onboarding/trust blocker.
  - **Variant C (Value-Anchored Mid Tier):** Upgraded offer at 2x-3x higher price (quarterly/annual or bundle anchor).
  - **Variant D (Premium / Concierge Tier):** High-touch upsell tier at a premium price.
- Evaluate all personas across all 4 variants with an explicit **Dual-Response None (`buy_gate`: true/false)** budget gate.
- In Mode A, run `scripts/ssr_and_sweetspot_engine.py --lang auto --intent-discount <factor> --chart sweetspot.svg` to compute Raw Intent, Dual-Response Buy %, Calibrated Expected Revenue per 100 Leads, Persona Sweet-Spot Heatmap, and the 4-panel SVG chart.

### Stage 3.5: Correlated Unit Economics Stress-Test, Red-Team & Conditional Dynamics

- Run a concise **Red-Team / Devil's Advocate** pass attacking the 3 weakest business assumptions.
- Load `references/advanced_dynamics_modules.md` to run any triggered modules (B2B DMU, Competitive Counter-Move, Month 1-12 Retention/Churn, Channel-Model Fit).
- In Mode A, run `scripts/unit_economics_monte_carlo.py --input ue.json --output ue_out.json --chart ue_risk.svg` (10,000 correlated trials with negative `conv_cac_corr` default `-0.55`, explicit `annual_repeat_orders` for non-recurring models, and optional `receivables_days` working capital drag for B2B) to generate P10/P50/P90 Net Profit, Break-Even Probability, and the 2-panel SVG Tornado chart. In Mode B, compute the Bear/Base/Bull Unit Economics table.

### Stage 4: Funnel Closing Stress-Test (Multi-Turn Closing Dialogue)

- Select **2 stalled personas** (score 2 or 3 on the winning variant) and simulate a realistic **3-turn closing dialogue** (WhatsApp, DM, or email) without letting the persona cave artificially.
- Deliver the winning, copy-ready follow-up script tailored to their exact objection.

### Stage 5: Executive Decision Memo, Deliverable Export & Human Calibration (PPI++)

- Load `references/decision_memo_and_rubrics.md` and emit the structured **Executive Decision Memo** with an explicit **GO / PIVOT / KILL** verdict, Epistemic Tagging, Pre-Mortem paired with Reference Class risk sizing, Assumption Ledger, and a 14-30 day low-cost field experiment plan.
- **Handoff to Financial Decision Canvas:** Include a compact 4-number handoff block (Calibrated Conversion, Blended CAC, Gross Margin, P10/P50 Net Cash Impact) ready for `@financial-decision-expert` 5-gate capital approval.
- If the user provides real human survey or conversion rows (`n >= 5`, recommended `n = 30-300`), run `scripts/aipw_ppi_calibrator.py --input cal.json --alpha 0.05` (Mode A) or the manual PPI bias adjustment (Mode B) to compute the de-biased estimate, exact confidence interval, and automatic Concept Shift verdict.

## Gotchas

- **Zero-dependency SSR embeddings:** `scripts/ssr_and_sweetspot_engine.py` computes exact SSR Eq. 7-9 math using pure-stdlib word (1-3 gram) + char (`char_wb` 3-5 gram) sublinear TF-IDF cosine similarity across language-matched EN or ID 6-anchor sets (`--lang auto`). State this transparently in one sentence when citing SSR figures.
- **Monte Carlo garbage-in & independence risk:** Anchor distributions in Stage 0 Reference Class base rates and Stage 3 calibrated conversion, keep `conv_cac_corr` negative (default `-0.55`) so P10 reflects realistic ad-efficiency risk, and tag unverified ranges as `[ASUMSI]`.
- **Relative lift over absolute forecast:** Anchor strategic choices on relative calibrated variant lift (e.g., Variant C yields 2.8x Variant A calibrated revenue), never on raw synthetic intent as guaranteed sales.
- **Academic Attribution:** This skill is a clean-room implementation by Binova Institute inspired by peer-reviewed literature listed in `references/papers_and_repos.md` and `ATTRIBUTIONS.md`; it is independent and not affiliated with or endorsed by any cited company or institution.
