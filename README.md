# Binova Business Simulator (`v1.0.0`)

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content_License-CC_BY--SA_4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Code License: Apache 2.0](https://img.shields.io/badge/Code_License-Apache_2.0-blue.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0_Stdlib_Only-0f766e.svg)](core/engine.mjs)
[![Binova Institute](https://img.shields.io/badge/By-Binova_Institute-191839.svg)](https://binovainstitute.com/business-simulator/)

**0 Dependencies · Stdlib-Only · Python + Node.js Verified Parity · Offline HTML App · Clean-Room Open Source**

An open-source 6-stage Business Simulator and Public AI Skill by **[Binova Institute](https://binovainstitute.com)** (PT Inovasi Berdampak Besar) to stress-test **Problem-Solution Fit**, **Product-Market Fit**, **Business Model Fit (Offer x Pricing x Unit Economics)**, and **Funnel Closing** before committing capital or engineering time.

- **Official Landing Page & Quick Preview:** https://binovainstitute.com/business-simulator/
- **Deep-Dive Guide (Blog):** https://binovainstitute.com/blog/business-simulator-validasi-ide-harga-unit-economics/
- **Machine-Readable Markdown:** https://binovainstitute.com/business-simulator/index.md
- **Agent Skills Discovery Index (SHA-256):** https://binovainstitute.com/.well-known/agent-skills/index.json

## Three Ways to Run

1. **As a 100% Offline Browser App (No Setup):**
   - Open [`app/index.html`](app/index.html) directly in any modern browser. Zero CDN calls, bilingual EN/ID toggle, interactive SSR WTP, 10,000-trial Correlated Monte Carlo, PPI++ Calibrator, SVG charts, and JSON export.
2. **As an Open-Source CLI & Library (Zero Dependencies):**
   - Run deterministic Python 3 stdlib scripts (`scripts/`) or Node.js ESM (`core/engine.mjs`) with zero `pip install` or `npm install` requirements.
   - Generate crisp vector **SVG charts** (4-panel Sweet-Spot + Heatmap and 2-panel Correlated Monte Carlo + Tornado Sensitivity).
   - Verify 100% mathematical parity across Python and Node.js anytime with `npm test` (5/5 parity tests).
3. **As a Public AI Skill (Gemini, Claude Code, Codex, Cursor):**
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

## Binova Open-Source Decision & Finance Ecosystem

Use **Business Simulator** alongside all 6 zero-dependency open-source tools from **Binova Institute**:

| Tool | Pillar | Purpose | Links |
| :--- | :--- | :--- | :--- |
| **[binova-cash-parser](https://github.com/binovainstitute/binova-cash-parser)** | Finance | Bank statement parsing and cash flow categorization | [GitHub](https://github.com/binovainstitute/binova-cash-parser) |
| **[binova-finance-calculator](https://github.com/binovainstitute/binova-finance-calculator)** | Finance | Quick BEP, cash runway, margin, and sensitivity calculator | [Web](https://binovainstitute.com/finance-calculator/) / [GitHub](https://github.com/binovainstitute/binova-finance-calculator) |
| **[Financial Review Canvas](https://github.com/binovainstitute/financial-review-canvas)** | Finance | 5-Pillar trailing financial statement diagnostic (v1.0.0) | [Web](https://binovainstitute.com/financial-review-canvas/) / [GitHub](https://github.com/binovainstitute/financial-review-canvas) |
| **[Financial Decision Canvas](https://github.com/binovainstitute/financial-decision-canvas)** | Finance | 5-Gate forward capital allocation stress-test (v1.2.0) | [Web](https://binovainstitute.com/financial-decision-canvas/) / [GitHub](https://github.com/binovainstitute/financial-decision-canvas) |
| **Business Simulator (this repo)** | Bisnis | 6-stage market, pricing WTP, and Monte Carlo unit economics (v1.0.0) | [Web](https://binovainstitute.com/business-simulator/) / [GitHub](https://github.com/binovainstitute/business-simulator) |
| **[binova-geo-radar](https://github.com/binovainstitute/binova-geo-radar)** | Inovasi | Live technical GEO/AEO scanner and 3-AI visibility audit (v1.0.0) | [Web](https://binovainstitute.com/geo-radar/) / [GitHub](https://github.com/binovainstitute/binova-geo-radar) |

## Learn, Apply & Connect with Binova Institute

- **Informal MBA & 26 Practical Playbooks**: https://binovainstitute.com/blog/
- **Boardroom Approval Pack (Corporate Clinics & Pilot Sessions)**: https://binovainstitute.com/boardroom-pack/
- **LinkedIn**: https://www.linkedin.com/company/binovainstitute/
- **Threads Ecosystem**: [@binovainstitute](https://www.threads.com/@binovainstitute) | [@bisnisframework](https://www.threads.com/@bisnisframework) | [@inovasiframework](https://www.threads.com/@inovasiframework)

## License & Academic Attribution

- **Code (`scripts/`, `core/`, `app/`, `test/`):** Apache License 2.0 (see `LICENSE` (Apache 2.0) and `LICENSE-CONTENT` (CC BY-SA 4.0) and `NOTICE`).
- **Methodology, Prompts & Guides (`SKILL.md`, `SKILL-chat.md`, `references/`):** CC BY-SA 4.0.
- **Academic Citations:** Independent clean-room implementation inspired by peer-reviewed literature listed in `ATTRIBUTIONS.md` and `references/papers_and_repos.md`. Not affiliated with or endorsed by any cited institution or vendor.
