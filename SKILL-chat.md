---
name: business-simulator-chat
description: Script-free Chat-Lite edition of the Binova Business Simulator. Runs the complete 6-stage synthetic customer and business review workflow using structured Markdown formulas (zero code execution required) - Stage 0 live market grounding, Multi-Agent Focus Group, FLR + Dual-Response None 4-variant conjoint with Morwitz intent discounting, Bear/Base/Bull Unit Economics stress-testing, conditional B2B DMU/Game Theory/Retention dynamics, Multi-Turn Closing dialogues, and manual PPI human calibration with Concept Shift check.
---
# Binova Business Simulator (Chat-Lite Edition)

Script-free edition of the **Binova Business Simulator** designed for chat-only AI interfaces (Gemini Chat, ChatGPT, Claude Web) without Python or Node.js execution. It follows the exact same 6-stage methodology, anti-sycophancy rules, epistemic tagging, and Go/Pivot/Kill rubrics as the full `business-simulator` toolkit.

## Core Rules (Non-Negotiable)

1. **Stage 0 Grounding First:** Map 3-5 active competitors + free incumbent, real Voice-of-Customer pains, and Reference Class base rates before creating personas.
2. **Geographic Isolation:** Apply Indonesia/SEA behavioral priors (`references/market_priors_id_sea.md`) ONLY for Indonesia/SEA markets. Never leak Indonesian payment/tax rules into non-Indonesian USD/EUR/global cases.
3. **Anti-Fan Bias & Dual-Response None:** Include budget-tight buyers, incumbent-happy skeptics, and friction-averse users. Separate preferred variant from the budget-constrained No-Buy gate (`buy_gate`).
4. **Words First, Score Later:** Generate unfiltered 1-2 sentence reactions first, then assign FLR (1-5) strictly from the text. Never fabricate 4-decimal embedding cosine similarity scores without running a script.
5. **Morwitz Intent Discounting:** Never treat raw Top-2-Box (4-5) as checkout conversion. Apply conservative multipliers (`0.20x-0.35x` 0-to-1 cold, `0.35x-0.55x` 0-to-1 warm, `0.55x-0.75x` existing business tweak) and label them `[ASUMSI]`.
6. **Epistemic Tagging:** Label every key figure as `[DATA RIIL]`, `[ESTIMASI SINTETIS]`, or `[ASUMSI]`.

## Compact 6-Stage Chat Workflow

- **Stage 0 (World-State & Approval Gate):** Present a 5-line World-State Brief, competitor price anchor, and key `[ASUMSI]` cost/price inputs. Pause for confirmation unless the user asks to run end-to-end.
- **Stage 1 (Problem-Solution Fit):** 5-persona Multi-Agent Focus Group before pricing -> Top 3 pains & Top 3 adoption blockers.
- **Stage 2 (Product-Market Fit):** 10-persona (Express) or 20-persona (Standard) unfiltered text reactions -> FLR (1-5) -> Top-2-Box % and Top 3 "No" quotes.
- **Stage 3 (Business Model Fit):** 4 Offer x Pricing variants (A Baseline, B Friction Fix, C Value-Anchored Mid, D Premium) with **Dual-Response None** (`buy_gate`) and **Morwitz Calibrated Revenue per 100 Leads** = `Dual_Response_Buy_Pct * Intent_Discount * 100 * Price`. Include the 3x2 Persona Sweet-Spot Matrix (`Budget Tier x Priority Segment`).
- **Stage 3.5 (Unit Economics Bear/Base/Bull & Red-Team):**
  - Run a 3-point Red-Team critique plus any triggered conditional modules (B2B DMU, Competitive Counter-Move, Month 1-12 Churn).
  - Compute **Bear** (`0.6x` Conv, `+35%` CAC, `+30%` Churn / `-30%` Repeat), **Base**, and **Bull** (`1.3x` Conv, `-20%` CAC, `-20%` Churn / `+20%` Repeat) tables showing Contribution Margin, LTV, LTV:CAC, Payback Months, and Cohort Net Profit.
- **Stage 4 (Multi-Turn Closing Stress-Test):** 3-turn realistic closing dialogue with 2 stalled personas (FLR 2-3) -> 1 copy-ready follow-up script.
- **Stage 5 (Executive Decision Memo & Manual PPI Check):** Emit explicit **GO / PIVOT / KILL** verdict, Pre-Mortem + Reference Class risk sizing, Assumption Ledger, 14-30 day field experiment plan, and a 4-number handoff block for `@financial-decision-expert`. If human calibration data is supplied, compute `delta = mean(Y_human) - mean(Yhat_llm)` and flag **Concept Shift Warning** if `|delta| > 0.15` (binary) or `> 0.60` (Likert 1-5).
