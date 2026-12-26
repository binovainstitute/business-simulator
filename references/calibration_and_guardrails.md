# Statistical Guardrails and Human Calibration (AIPW / PPI)

## 1. Two Core Failure Modes of Pure LLM Panels

Based on Tigre and Souto (2026, arXiv:2609.13148) and Maier et al. (2025, arXiv:2510.08338):

1. **Covariate Shift:** LLM-generated personas drift toward younger, higher-educated, Western, or overly enthusiastic profiles unless explicitly stratified against real target-market demographics.
2. **Concept Shift:** Even with accurate demographics, LLMs can misjudge how a specific subgroup reacts to a novel product (subgroup errors of 10-30 percentage points, over-positivity bias, or up to 3x WTP inflation on unfamiliar attributes).

## 2. Demographic Reliability Rules

- **Reliable signals in LLM panels:** Age cohorts, income/budget sensitivity, price tiers, and incumbent/setup friction.
- **Unreliable signals in LLM panels:** Gender differences, granular sub-regional differences, and ethnicity. Never make high-stakes targeting decisions based on synthetic gender or ethnic splits alone.

## 3. When to Trust, Correct, or Abandon Synthetic Results

- **Trust (Zero-Shot Screening):** Use SSR + FLR zero-shot strictly to **rank** 3-10 concepts, eliminate obvious losers, and uncover qualitative objections before spending money.
- **Correct (Hybrid AIPW / PPI Calibration):** Before locking public pricing or committing ad spend, collect a small real human calibration sample (**n = 30-50 minimum for startup screening; n = 50-300 for formal pricing precision**) using the exact same question/variants. Run `scripts/aipw_ppi_calibrator.py` to compute the de-biased mean:

  `theta_PPI = mean(Y_hat_synthetic) + mean(Y_human_cal - Y_hat_cal)`

  In PPI++ / AIPW, the tuning weight `lambda` scales the synthetic contribution based on the covariance between synthetic and real human responses on the calibration set, guaranteeing valid confidence intervals even if the LLM is biased.
- **Abandon Pure Synthetic:** If the product creates a brand-new category with almost no online human discourse, treat synthetic outputs purely as creative brainstorming and go straight to 10-15 real customer interviews.
