#!/usr/bin/env python3
"""
Binova Business Simulator - Prediction-Powered Inference (PPI++) & Concept Shift Calibrator
100% Python Standard Library (0 external dependencies).

Clean-room implementation inspired by:
- Prediction-Powered Inference / PPI++ (Angelopoulos et al., UC Berkeley)
- Doubly Robust AIPW Calibration & Concept Shift Diagnostics (Tigre & Souto, 2026, arXiv:2609.13148)

License: Apache-2.0 (code) | Binova Institute (https://binovainstitute.com)

Usage:
    python3 aipw_ppi_calibrator.py --input calibration.json [--alpha 0.05] [--shift-threshold 0.15]
"""

import argparse
import json
import math


def round_to(val, digits=0):
    f = 10.0 ** digits
    r = math.floor(abs(val) * f + 0.5 + 1e-12) / f
    return -r if val < 0 and r != 0.0 else r


def norm_ppf(p):
    """Peter Acklam's rational approximation for inverse standard normal CDF (< 1.15e-9 error)."""
    if p <= 0.0 or p >= 1.0:
        raise ValueError("Probability p must be strictly between 0 and 1.")
    a = [
        -3.969683028665376e01,
        2.209460984245205e02,
        -2.759285104469687e02,
        1.383577518672690e02,
        -3.066479806614716e01,
        2.506628277459239e00,
    ]
    b = [
        -5.447609879822406e01,
        1.615858368580409e02,
        -1.556989798598866e02,
        6.680131188771972e01,
        -1.328068155288572e01,
    ]
    c = [
        -7.784894002430293e-03,
        -3.223964580411365e-01,
        -2.400758277161838e00,
        -2.549732539343734e00,
        4.374664141464968e00,
        2.938163982698783e00,
    ]
    d = [
        7.784695709041462e-03,
        3.224671290700398e-01,
        2.445134137142996e00,
        3.754408661907416e00,
    ]
    plow = 0.02425
    phigh = 1.0 - plow
    if p < plow:
        q = math.sqrt(-2.0 * math.log(p))
        return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
        )
    if p > phigh:
        q = math.sqrt(-2.0 * math.log(1.0 - p))
        return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / (
            (((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1.0
        )
    q = p - 0.5
    r = q * q
    return (
        (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q
        / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1.0)
    )


def mean(arr):
    return sum(arr) / len(arr)


def sample_var(arr):
    n = len(arr)
    if n < 2:
        return 0.0
    m = mean(arr)
    return sum((x - m) ** 2 for x in arr) / (n - 1)


def sample_cov(xs, ys):
    n = len(xs)
    if n < 2:
        return 0.0
    mx, my = mean(xs), mean(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (n - 1)


def ppi_plus_mean(y_cal, yhat_cal, yhat_unlabeled, alpha=0.05, shift_threshold=None):
    y_cal = [float(v) for v in y_cal]
    yhat_cal = [float(v) for v in yhat_cal]
    yhat_unlabeled = [float(v) for v in yhat_unlabeled]

    n = len(y_cal)
    N = len(yhat_unlabeled)
    if n != len(yhat_cal):
        raise ValueError("Y_human_cal and Yhat_llm_cal must have equal length.")
    if n < 5 or N < 5:
        raise ValueError("Need at least 5 calibration samples and 5 synthetic samples.")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must be strictly between 0 and 1.")

    cov = sample_cov(y_cal, yhat_cal)
    var_yhat = sample_var(yhat_cal)
    if var_yhat > 1e-12:
        lam = max(0.0, min(1.0, cov / ((1.0 + n / N) * var_yhat)))
    else:
        lam = 0.0

    rects = [y - lam * yh for y, yh in zip(y_cal, yhat_cal)]
    theta_ppi = lam * mean(yhat_unlabeled) + mean(rects)

    var_rect = sample_var(rects) / n
    var_syn = (lam ** 2) * sample_var(yhat_unlabeled) / N
    se = math.sqrt(max(var_rect + var_syn, 0.0))

    z = norm_ppf(1.0 - alpha / 2.0)
    ci_low = theta_ppi - z * se
    ci_high = theta_ppi + z * se

    naive_llm_mean = mean(yhat_unlabeled)
    human_only_mean = mean(y_cal)
    human_only_se = math.sqrt(sample_var(y_cal) / n)

    # Concept shift diagnostic: delta = mean(Y_human_cal - Yhat_llm_cal)
    bias_delta = mean([y - yh for y, yh in zip(y_cal, yhat_cal)])
    abs_bias = abs(bias_delta)
    # Detect scale: binary [0,1] uses 0.15 default threshold; Likert [1,5] scales 4x -> 0.60
    max_val = max(max(y_cal), max(yhat_cal), max(yhat_unlabeled))
    scale_type = "likert_1_5" if max_val > 1.5 else "binary_0_1"
    eff_threshold = (
        float(shift_threshold)
        if shift_threshold is not None
        else (0.60 if scale_type == "likert_1_5" else 0.15)
    )
    concept_shift_detected = abs_bias > eff_threshold

    if concept_shift_detected and lam < 0.25:
        decision_rule = "ABANDON_SYNTHETIC_SEVERE_SHIFT"
    elif concept_shift_detected:
        decision_rule = "CORRECT_WITH_PPI_SHIFT_WARNING"
    else:
        decision_rule = "TRUST_AND_CALIBRATE_PPI"

    var_red = (1.0 - (se ** 2) / max(human_only_se ** 2, 1e-12)) * 100.0 if human_only_se > 1e-12 else 0.0

    return {
        "n_human_calibration": n,
        "N_synthetic_unlabeled": N,
        "alpha": alpha,
        "z_critical": round_to(z, 6),
        "scale_detected": scale_type,
        "optimal_lambda": round_to(lam, 3),
        "naive_llm_mean": round_to(naive_llm_mean, 4),
        "human_only_mean": round_to(human_only_mean, 4),
        "human_only_se": round_to(human_only_se, 4),
        "bias_delta": round_to(bias_delta, 4),
        "shift_threshold": round_to(eff_threshold, 4),
        "concept_shift_detected": concept_shift_detected,
        "decision_rule": decision_rule,
        "calibrated_ppi_mean": round_to(theta_ppi, 4),
        "calibrated_ppi_se": round_to(se, 4),
        "ci_level_pct": round_to((1.0 - alpha) * 100.0, 1),
        "ci_bounds": [round_to(ci_low, 4), round_to(ci_high, 4)],
        "variance_reduction_pct": round_to(var_red, 1),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Binova Business Simulator - PPI++ & Concept Shift Calibrator (0-dep)"
    )
    parser.add_argument("--input", required=True)
    parser.add_argument("--alpha", type=float, default=None)
    parser.add_argument("--shift-threshold", type=float, default=None)
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    alpha = args.alpha if args.alpha is not None else float(data.get("alpha", 0.05))
    res = ppi_plus_mean(
        data["Y_human_cal"],
        data["Yhat_llm_cal"],
        data["Yhat_llm_unlabeled"],
        alpha=alpha,
        shift_threshold=args.shift_threshold,
    )
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
