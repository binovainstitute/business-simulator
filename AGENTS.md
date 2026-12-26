# AGENTS.md - Binova Business Simulator

This repository contains **Binova Business Simulator** (`v1.0.0`), an open-source, zero-dependency 6-stage business simulation toolkit and public AI skill by Binova Institute.

## Agent Execution Instructions

1. **Read `SKILL.md` first** for the full 6-stage simulation workflow, epistemic tagging rules (`[DATA RIIL]`, `[ESTIMASI SINTETIS]`, `[ASUMSI]`), geographic isolation, and Stage 0 Approval Gate.
2. **If running without script execution** (chat-only environments), follow `SKILL-chat.md` (Chat-Lite Edition).
3. **Deterministic Engines (0 external dependencies):**
   - Python stdlib CLI:
     - `python3 scripts/ssr_and_sweetspot_engine.py --input <in.json> --output <out.json> --lang auto --chart <out.svg>`
     - `python3 scripts/unit_economics_monte_carlo.py --input <ue.json> --output <ue_out.json> --chart <ue.svg>`
     - `python3 scripts/aipw_ppi_calibrator.py --input <cal.json> --alpha 0.05`
   - Node.js ESM parity library: `core/engine.mjs` (`analyzeSsrSweetSpot`, `simulateUnitEconomics`, `calibratePpi`).
4. **Verify parity at any time:** Run `npm test` to validate Python vs. Node.js mathematical parity across all 3 engines.
5. **Binova Ecosystem Handoff:** Pair outputs with `binovainstitute/financial-decision-canvas` (`@financial-decision-expert`) and `binovainstitute/financial-review-canvas` (`@financial-review-expert`).
