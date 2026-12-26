# Binova Business Simulator (`v1.0.0`)

**0 Dependencies · Stdlib-Only · Python + Node.js Verified Parity · Clean-Room Open Source**

An open-source 6-stage Business Simulator and Public AI Skill by **[Binova Institute](https://binovainstitute.com)** (PT Inovasi Berdampak Besar) to stress-test **Problem-Solution Fit**, **Product-Market Fit**, **Business Model Fit (Offer x Pricing x Unit Economics)**, and **Funnel Closing** before committing capital or engineering time.

## Two Ways to Run

1. **As an Open-Source CLI, Library & Offline Web App (Zero Dependencies):**
   - Open `app/index.html` directly in any browser (100% offline, zero server or CDN calls) to run SSR Pricing, Correlated Monte Carlo, and PPI++ Human Calibration interactively.
   - Run deterministic Python 3 stdlib scripts (`scripts/`) or Node.js ESM (`core/engine.mjs`) with zero `pip install` or `npm install` requirements.
   - Generate crisp vector **SVG charts** (4-panel Sweet-Spot + Heatmap and 2-panel Correlated Monte Carlo + Tornado Sensitivity).
   - Verify 100% mathematical parity across Python and Node.js anytime with `npm test`.
2. **As a Public AI Skill (Gemini, Claude Code, Codex, Cursor):**
   - Full Engine Skill: `SKILL.md` (with `AGENTS.md` and `.claude-plugin/marketplace.json`).
   - Script-Free Chat-Lite Edition: `SKILL-chat.md` (for chat-only interfaces).

## Core Statistical Engines

| Engine | Python CLI (`scripts/`) | Node.js API (`core/engine.mjs`) | Key Capabilities |
| :--- | :--- | :--- | :--- |
| **Bilingual SSR & Sweet-Spot** | `ssr_and_sweetspot_engine.py` | `analyzeSsrSweetSpot()` | Auto-detected EN/ID 6-anchor SSR (Eq. 7-9), Dual-Response None (`buy_gate`), Morwitz `intent_discount`, KS & Pearson metrics, 4-panel SVG |
| **Correlated Monte Carlo** | `unit_economics_monte_carlo.py` | `simulateUnitEconomics()` | 10,000-trial Gaussian Copula (`conv_cac_corr`), recurring & `annual_repeat_orders` models, B2B `receivables_days` working capital drag, P10/P50/P90, 2-panel Tornado SVG |
| **PPI++ & Concept Shift** | `aipw_ppi_calibrator.py` | `calibratePpi()` | Optimal PPI++ `lambda*`, exact Acklam normal inverse CDF for any `alpha`, automatic Concept Shift detection & `TRUST / CORRECT / ABANDON` rule |

## Quickstart

```bash
# 1. Verify Python <-> Node.js mathematical parity (0 dependencies)
npm test

# 2. Run Bilingual SSR & Sweet-Spot Engine
python3 scripts/ssr_and_sweetspot_engine.py --input examples/ssr_sample.json --output out_ssr.json --lang auto --chart sweetspot.svg

# 3. Run 10,000-trial Correlated Monte Carlo Unit Economics
python3 scripts/unit_economics_monte_carlo.py --input examples/ue_sample.json --output out_ue.json --chart ue_risk.svg

# 4. Run PPI++ Human Calibration & Concept Shift Check
python3 scripts/aipw_ppi_calibrator.py --input examples/ppi_sample.json --alpha 0.05
```

## Binova CFO Open-Source Collection

- **[Financial Review Canvas](https://github.com/binovainstitute/financial-review-canvas)** (`v1.0.0`): Audit trailing 3 to 24 month financial statements before making capital decisions.
- **[Financial Decision Canvas](https://github.com/binovainstitute/financial-decision-canvas)** (`v1.2.0`): Stress-test capital decisions across 5 financial gates.
- **[Business Simulator](https://github.com/binovainstitute/business-simulator)** (`v1.0.0`): Validate market demand, pricing sweet spots, unit economics risk, and sales closing scripts.

## License & Academic Attribution

- **Code (`scripts/`, `core/`, `app/`, `test/`):** Apache License 2.0 (see `LICENSE` and `NOTICE`).
- **Methodology, Prompts & Guides (`SKILL.md`, `SKILL-chat.md`, `references/`):** CC BY-SA 4.0.
- **Academic Citations:** Independent clean-room implementation inspired by peer-reviewed literature listed in `ATTRIBUTIONS.md` and `references/papers_and_repos.md`. Not affiliated with or endorsed by any cited institution or vendor.
