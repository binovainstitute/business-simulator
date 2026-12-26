# Execution Mode Router, Depth Tiers, Approval Gate & No-Code Engine

Use this guide at the start of every simulation to pick the right execution mode, depth tier, case track, and active modules without wasting context or breaking in environments without Python execution.

## 1. Execution Mode Selection

Evaluate the current runtime environment and user goal:

- **Mode A: Full Python Engine Mode (Default when Python sandbox is available)**
  - Use when running in an environment with bash/Python execution and the user wants full statistical precision, 4-panel SVG charts (zero dependencies), and correlated Monte Carlo P10/P50/P90 risk charts.
  - Scripts used:
    - `scripts/ssr_and_sweetspot_engine.py` (Stage 2-3: bilingual EN/ID 6-anchor SSR, Dual-Response None + Morwitz calibrated conversion/revenue, KS similarity, Persona Sweet-Spot Heatmap)
    - `scripts/unit_economics_monte_carlo.py` (Stage 3.5: 10,000-trial correlated Monte Carlo P10/P50/P90, Break-Even Probability, optional B2B CCC working capital, Tornado Sensitivity chart)
    - `scripts/aipw_ppi_calibrator.py` (Stage 5: PPI++ / AIPW de-biasing with exact `alpha` CI (Acklam normal inverse CDF, zero dependencies) and automatic Concept Shift warning)

- **Mode B: Structured No-Code Reasoning Mode (Fallback or Fast Audit)**
  - Use when Python execution is unavailable, disabled, or when the user asks for a rapid strategic review without chart generation.
  - Run the exact same 6-stage logic using the structured formulas in Section 4 below. Do not fabricate exact 4-decimal cosine similarity scores; instead report transparent FLR distributions, Dual-Response None rates, Bear/Base/Bull Unit Economics, and manual PPI calibration formulas.

## 2. Three-Tier Depth Router & Stage 0 Approval Gate

Select the depth tier that matches the user's decision stakes:

- **Tier 1: Express Screening (10 Personas, Mode B)**
  - Best for early-stage brainstorming or quick sanity checks before committing deeper time.
  - Runs compact Stage 0 + 10-persona Stage 2/3 screen + Bear/Base/Bull Unit Economics + Go/Pivot/Kill verdict.
- **Tier 2: Standard Pro (25 Personas, Mode A  -  Default)**
  - Best for full offer/pricing validation, business reviews, and WTP sweet-spot optimization.
  - Runs all 6 stages with 25 stratified personas, 4 variants (100 evaluations), bilingual SSR + Dual-Response/Morwitz 4-panel chart, and 10,000-trial correlated Monte Carlo + Tornado chart.
- **Tier 3: Boardroom Deep Dive (25 Personas, Mode A + Executive Deliverable)**
  - Best for high-stakes launches, corporate investment committees, or executive committee diligence.
  - Runs everything in Standard Pro + all triggered Advanced Dynamics modules (DMU, Game Theory, Retention) + generates an exportable **Executive HTML/PDF Report** or **Spreadsheet Unit Economics Model**.

**Stage 0 Approval Gate (Token-Saving Check):**
- In **Standard Pro** and **Boardroom** tiers, after completing Stage 0 (5-line World-State Brief, competitor pricing anchor, and key `[ASUMSI]` cost/price inputs), pause for 1 brief confirmation before running the 100-evaluation conjoint and Monte Carlo simulations, **unless** the user explicitly instructs "langsung jalan penuh / run end-to-end without pausing".

## 3. Case Track, Cross-Skill Handoff & Module Router

Detect two dimensions during Intake (Stage 0) and load only the relevant reference files:

1. **Case Track:**
   - **Track 1: 0-to-1 New Idea / Unlaunched Offer** -> Apply stricter intent-to-action discount factors (Morwitz et al. 2007), mandatory Stage 0 Reference Class base rates, and Dual-Response None conjoint.
   - **Track 2: Existing Business Review / Funnel Audit** -> Ingest real business data first (actual price, conversion rate, CAC, churn, win/loss notes, customer complaints). Use real numbers as `[DATA RIIL]` anchors and apply lighter intent-to-action discounting on incremental offer tweaks.
2. **Cross-Skill Handoff:**
   - If the user attaches or references outputs from `@financial-review-expert` (audited trailing financials), `@financial-decision-expert` (5-gate capital test), or a financial spreadsheet, ingest those verified facts directly into Stage 0 as `[DATA RIIL]` and skip redundant intake questions.
3. **Conditional Advanced Modules (load `references/advanced_dynamics_modules.md` only when triggered):**
   - **B2B Buying Committee (DMU):** Activate whenever ACV > Rp15jt/yr (or $1,000/yr) or purchase requires 2+ internal approvers.
   - **Competitive Counter-Move (Game Theory):** Activate in crowded categories, marketplace/platform-dependent models, or easily cloned software/info-products.
   - **Post-Purchase Retention & Churn (Month 1-12):** Activate for subscriptions, memberships, SaaS, retainers, or repeat-purchase FMCG.
   - **Channel-Model Fit & Unit Economics Stress-Test:** Always run at least the lightweight Bear/Base/Bull version in Stage 3.5; run full correlated Monte Carlo when CAC, margin, and churn/repeat inputs are available.

## 4. No-Code Analytical Engine Formulas

When operating in **Mode B (No-Code Reasoning Mode)**, execute calculations transparently using these exact formulas:

### A. Structured Proxy-SSR + Free-Text Likert Rating (FLR) (Stage 2)

1. Generate unfiltered 1-2 sentence free-text reactions for all personas before assigning any score.
2. Assign **FLR (1-5)** strictly from each reaction text (`5 = definite buy`, `4 = likely buy`, `3 = fence/conditional`, `2 = unlikely`, `1 = definite no`).
3. Compute **Top-2-Box %** = `(Count of 4s + Count of 5s) / N * 100`.
4. Apply the **Intent-to-Action Discount Factor** from `references/market_priors_id_sea.md` to estimate realistic **Discounted Buy %** (never treat raw Top-2-Box % as literal checkout conversion).

### B. Dual-Response Conjoint & Expected Revenue (Stage 3)

For each of the 4 variants (A, B, C, D) on the same persona panel:

1. **Step 1 (Preference):** Record which variant the persona prefers if forced to choose.
2. **Step 2 (Budget-Constrained No-Buy Gate):** Ask: "Given your actual monthly budget and current workaround, would you genuinely pay for your chosen option today, or opt out (No-Buy)?"
3. **Dual-Response Buy %** = `(Count passing both FLR >= 4 AND Step 2 = Buy) / N`.
4. **Calibrated Conversion %** = `Dual-Response Buy % * Morwitz Intent Discount Factor`.
5. **Calibrated Expected Revenue per 100 Qualified Leads** = `Calibrated Conversion % * 100 * Normalized Period Price`.
6. **Subgroup Sweet-Spot Matrix:** Cross-tabulate `Income/Budget Tier (3 rows)` x `Readiness/Priority Segment (2 cols)` to expose the **Bullseye ICP** and **0% Dead Zone**.

### C. Bear / Base / Bull Unit Economics Sensitivity (Stage 3.5 No-Code)

When Monte Carlo Python is not run, compute a 3-scenario Unit Economics table using consistent formulas:

- `Contribution Margin per Customer (Period 1)` = `Price * Gross Margin % - Variable Fulfillment Cost`
- `LTV (Gross Profit)` = `(ARPU * Gross Margin %) / Monthly Churn Rate` (for recurring) or `Avg Order Value * Gross Margin % * Annual Repeat Orders` (for transactional)
- `LTV:CAC Ratio` = `LTV / Blended CAC`
- `CAC Payback (Months)` = `Blended CAC / (Monthly ARPU * Gross Margin %)`
- **Bear Case:** P25 conversion (or 0.6x Base), +35% CAC, +30% churn (or -30% repeat).
- **Base Case:** Calibrated Stage 3 conversion, Stage 0 benchmark CAC, Base churn/repeat.
- **Bull Case:** 1.3x Base conversion, -20% CAC, -20% churn (or +20% repeat).

### D. Manual PPI / AIPW Calibration Check (Stage 5 No-Code)

When the user supplies `n = 15-50` real human responses alongside synthetic predictions on matching profiles:

- `Bias Estimate (delta)` = `mean(Y_human_cal) - mean(Yhat_llm_cal)`
- `Calibrated Estimate (theta_PPI)` = `mean(Yhat_llm_unlabeled) + delta`
- Flag **Concept Shift Warning** if `|delta| > 0.15` (15 percentage points on binary conversion) and shift decision weight toward real human data.
