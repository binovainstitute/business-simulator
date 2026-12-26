#!/usr/bin/env python3
"""
Binova Business Simulator - Correlated Unit Economics Monte Carlo & Tornado Engine
100% Python Standard Library (0 external dependencies).

Clean-room implementation inspired by:
- Monte Carlo Risk Analysis & Flaw of Averages (Hertz, 1964; Savage, 2002)
- Gaussian Copula correlated sampling for CAC vs. Conversion Rate stress-testing
- Optional B2B Working Capital / Receivables Financing Cost (CCC drag)

Uses Mulberry32 PRNG for exact bit-level parity with Node.js (core/engine.mjs).
License: Apache-2.0 (code) | Binova Institute (https://binovainstitute.com)

Usage:
    python3 unit_economics_monte_carlo.py --input ue_config.json --output ue_results.json [--chart ue_risk.svg]
"""

import argparse
import json
import math


class Mulberry32:
    """Deterministic 32-bit PRNG identical across Python and Node.js."""

    def __init__(self, seed=42):
        self.state = int(seed) & 0xFFFFFFFF

    def next(self):
        self.state = (self.state + 0x6D2B79F5) & 0xFFFFFFFF
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t = (t ^ ((t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296.0


def standard_normal_pair(rng):
    u1 = max(rng.next(), 1e-12)
    u2 = rng.next()
    r = math.sqrt(-2.0 * math.log(u1))
    theta = 2.0 * math.pi * u2
    return r * math.cos(theta), r * math.sin(theta)


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def inv_triangular(u, spec):
    low, mode, high = float(spec["low"]), float(spec["mode"]), float(spec["high"])
    if low == high:
        return mode
    if low > high:
        low, high = high, low
    mode = min(max(mode, low), high)
    fc = (mode - low) / (high - low)
    if u < fc:
        return low + math.sqrt(max(u * (high - low) * (mode - low), 0.0))
    return high - math.sqrt(max((1.0 - u) * (high - low) * (high - mode), 0.0))


def round_to(val, digits=0):
    f = 10.0 ** digits
    r = math.floor(abs(val) * f + 0.5 + 1e-12) / f
    return -r if val < 0 and r != 0.0 else r


def percentile(sorted_arr, p):
    n = len(sorted_arr)
    if n == 0:
        return 0.0
    if n == 1:
        return float(sorted_arr[0])
    pos = (p / 100.0) * (n - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, n - 1)
    frac = pos - lo
    return float(sorted_arr[lo] + frac * (sorted_arr[hi] - sorted_arr[lo]))


def pct_summary(arr):
    s = sorted(arr)
    n = len(s)
    return {
        "p10": round_to(percentile(s, 10), 2),
        "p50": round_to(percentile(s, 50), 2),
        "p90": round_to(percentile(s, 90), 2),
        "mean": round_to(sum(s) / n, 2) if n else 0.0,
    }


def compute_single(conv, cac, gm, churn_or_repeat, price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital):
    customers = leads * max(conv, 0.0)
    unit_gp = price * max(gm, 0.0)
    if is_recurring:
        ltv = unit_gp / max(churn_or_repeat, 0.005)
    else:
        ltv = unit_gp * max(churn_or_repeat, 1.0)
    payback_mo = cac / max(unit_gp, 1e-6)
    ltv_cac = ltv / max(cac, 1e-6)

    # Optional B2B working capital financing drag from receivables (NET 30/60/90)
    wc_tied = customers * price * (max(receivables_days, 0.0) / 30.0)
    wc_drag = wc_tied * (max(cost_of_capital, 0.0) / 12.0)

    net_profit = customers * (ltv - cac) - fixed_cost - wc_drag
    return net_profit, ltv_cac, payback_mo, ltv, wc_tied


def resolve_fourth_dist(dists, is_recurring):
    if is_recurring:
        return "monthly_churn", dists["monthly_churn"], "Monthly Churn Rate"
    if "annual_repeat_orders" in dists:
        return "annual_repeat_orders", dists["annual_repeat_orders"], "Annual Repeat Orders"
    # Backward-compatible fallback if only monthly_churn was supplied for non-recurring
    c = dists["monthly_churn"]
    fallback = {
        "low": round_to(1.0 + max(1.0 - float(c["high"]), 0.0), 4),
        "mode": round_to(1.0 + max(1.0 - float(c["mode"]), 0.0), 4),
        "high": round_to(1.0 + max(1.0 - float(c["low"]), 0.0), 4),
    }
    return "annual_repeat_orders", fallback, "Annual Repeat Orders"


def run_tornado(dists, price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital):
    k4, d4, lbl4 = resolve_fourth_dist(dists, is_recurring)
    active = {
        "conversion_rate": dists["conversion_rate"],
        "cac": dists["cac"],
        "gross_margin": dists["gross_margin"],
        k4: d4,
    }
    labels = {
        "conversion_rate": "Conversion Rate",
        "cac": "Customer Acquisition Cost (CAC)",
        "gross_margin": "Gross Margin %",
        k4: lbl4,
    }
    base = {k: float(v["mode"]) for k, v in active.items()}
    base_profit = compute_single(
        base["conversion_rate"], base["cac"], base["gross_margin"], base[k4],
        price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital
    )[0]

    tornado = []
    for k, spec in active.items():
        lo_args = dict(base)
        hi_args = dict(base)
        lo_args[k] = float(spec["low"])
        hi_args[k] = float(spec["high"])
        p_lo = compute_single(
            lo_args["conversion_rate"], lo_args["cac"], lo_args["gross_margin"], lo_args[k4],
            price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital
        )[0]
        p_hi = compute_single(
            hi_args["conversion_rate"], hi_args["cac"], hi_args["gross_margin"], hi_args[k4],
            price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital
        )[0]
        tornado.append({
            "variable": k,
            "label": labels[k],
            "profit_at_low": round_to(p_lo, 2),
            "profit_at_high": round_to(p_hi, 2),
            "swing": round_to(abs(p_hi - p_lo), 2),
        })

    tornado.sort(key=lambda x: x["swing"], reverse=True)
    return base_profit, tornado


def esc_xml(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def render_svg_dashboard(net_profits, summary, tornado, cfg, chart_path):
    width, height = 1200, 480
    title = cfg.get("title", "Unit Economics Stress-Test")
    curr_sym = cfg.get("currency_symbol", "$")
    curr_div = float(cfg.get("currency_divisor", 1.0))
    curr_unit = cfg.get("currency_unit_label", curr_sym)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" style="font-family:system-ui,-apple-system,sans-serif;background:#ffffff;">',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
        f'<text x="600" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="#0f172a">{esc_xml(title)} - Correlated Monte Carlo (N={summary["n_trials"]:,}, rho={summary["conv_cac_corr"]})</text>',
        f'<text x="600" y="54" text-anchor="middle" font-size="12" fill="#475569">P(Break-Even) = {summary["prob_break_even_pct"]}% | P(LTV:CAC >= 3x) = {summary["prob_ltv_cac_ge_3_pct"]}% | Binova Business Simulator</text>',
    ]

    # Panel A: Histogram
    px, py, pw, ph = 30, 74, 555, 376
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')
    parts.append(f'<text x="{px+18}" y="{py+26}" font-size="13.5" font-weight="700" fill="#0f172a">A. Net Cohort Contribution Distribution ({esc_xml(curr_unit)})</text>')

    scaled = [v / curr_div for v in net_profits]
    mn, mx = min(scaled), max(scaled)
    if mx <= mn:
        mx = mn + 1.0
    n_bins = 32
    bin_w = (mx - mn) / n_bins
    counts = [0] * n_bins
    for v in scaled:
        idx = min(int((v - mn) / bin_w), n_bins - 1)
        counts[idx] += 1
    max_c = max(counts) or 1

    cx, cy, cw, ch = px + 40, py + 52, pw - 65, ph - 115
    parts.append(f'<line x1="{cx}" y1="{cy+ch}" x2="{cx+cw}" y2="{cy+ch}" stroke="#94a3b8"/>')
    bw_px = cw / n_bins
    for i, c in enumerate(counts):
        bh = (c / max_c) * ch
        bx = cx + i * bw_px
        by = cy + ch - bh
        bin_mid = mn + (i + 0.5) * bin_w
        fill = "#10b981" if bin_mid >= 0 else "#f97316"
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{max(bw_px-1.2, 1.0):.1f}" height="{bh:.1f}" fill="{fill}" opacity="0.78"/>')

    def x_pos(val):
        return cx + ((val - mn) / (mx - mn)) * cw

    p10 = summary["net_profit"]["p10"] / curr_div
    p50 = summary["net_profit"]["p50"] / curr_div
    p90 = summary["net_profit"]["p90"] / curr_div
    markers = [(0.0, "#dc2626", "6,3", "BE=0"), (p10, "#d97706", "3,3", f"P10:{p10:.1f}"), (p50, "#0f766e", "", f"P50:{p50:.1f}"), (p90, "#0284c7", "3,3", f"P90:{p90:.1f}")]
    for idx, (val, col, dash, lbl) in enumerate(markers):
        if mn <= val <= mx:
            xp = x_pos(val)
            d_attr = f' stroke-dasharray="{dash}"' if dash else ""
            parts.append(f'<line x1="{xp:.1f}" y1="{cy}" x2="{xp:.1f}" y2="{cy+ch}" stroke="{col}" stroke-width="1.8"{d_attr}/>')
        lx = px + 40 + idx * 124
        parts.append(f'<text x="{lx}" y="{py+ph-20}" font-size="10.5" font-weight="700" fill="{col}">{esc_xml(lbl)}</text>')

    # Panel B: Tornado
    px, py, pw, ph = 615, 74, 555, 376
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')
    parts.append(f'<text x="{px+18}" y="{py+26}" font-size="13.5" font-weight="700" fill="#0f172a">B. Tornado Sensitivity (Top Profit Risk Drivers)</text>')

    base_p = summary["base_deterministic_profit"] / curr_div
    all_t = [base_p] + [t["profit_at_low"] / curr_div for t in tornado] + [t["profit_at_high"] / curr_div for t in tornado]
    tmin, tmax = min(all_t), max(all_t)
    if tmax <= tmin:
        tmax = tmin + 1.0
    tx, ty, tw, th = px + 185, py + 58, pw - 210, ph - 115

    def tx_pos(v):
        return tx + ((v - tmin) / (tmax - tmin)) * tw

    bx0 = tx_pos(base_p)
    row_h = th / max(len(tornado), 1)
    for idx, item in enumerate(tornado):
        ry = ty + idx * row_h + row_h * 0.2
        bh = row_h * 0.56
        lo = min(item["profit_at_low"], item["profit_at_high"]) / curr_div
        hi = max(item["profit_at_low"], item["profit_at_high"]) / curr_div
        x_lo, x_hi = tx_pos(lo), tx_pos(hi)
        parts.append(f'<text x="{tx-10}" y="{ry+bh/2+4:.1f}" text-anchor="end" font-size="10.5" fill="#334155">{esc_xml(item["label"][:24])}</text>')
        if bx0 > x_lo:
            parts.append(f'<rect x="{x_lo:.1f}" y="{ry:.1f}" width="{bx0-x_lo:.1f}" height="{bh:.1f}" rx="3" fill="#f97316" opacity="0.85"/>')
        if x_hi > bx0:
            parts.append(f'<rect x="{bx0:.1f}" y="{ry:.1f}" width="{x_hi-bx0:.1f}" height="{bh:.1f}" rx="3" fill="#10b981" opacity="0.85"/>')
    parts.append(f'<line x1="{bx0:.1f}" y1="{ty}" x2="{bx0:.1f}" y2="{ty+th}" stroke="#0f172a" stroke-width="1.6"/>')
    parts.append(f'<text x="{bx0:.1f}" y="{ty+th+18}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Base: {esc_xml(curr_sym)}{base_p:.1f}</text>')
    parts.append(f'<rect x="{tx}" y="{py+ph-24}" width="10" height="10" rx="2" fill="#f97316"/>')
    parts.append(f'<text x="{tx+15}" y="{py+ph-15}" font-size="10.5" fill="#334155">Downside</text>')
    parts.append(f'<rect x="{tx+105}" y="{py+ph-24}" width="10" height="10" rx="2" fill="#10b981"/>')
    parts.append(f'<text x="{tx+120}" y="{py+ph-15}" font-size="10.5" fill="#334155">Upside</text>')

    parts.append("</svg>")
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def simulate(cfg):
    n = int(cfg.get("n_trials", 10000))
    seed = int(cfg.get("seed", 42))
    rng = Mulberry32(seed)
    dists = cfg["distributions"]
    price = float(cfg["price"])
    leads = float(cfg.get("leads_per_month", 500))
    fixed_cost = float(cfg.get("fixed_monthly_cost", 0.0))
    is_recurring = bool(cfg.get("is_recurring", True))
    rho = max(-0.95, min(0.95, float(cfg.get("conv_cac_corr", -0.55))))
    receivables_days = float(cfg.get("receivables_days", 0.0))
    cost_of_capital = float(cfg.get("annual_cost_of_capital", 0.12))

    _, d4, _ = resolve_fourth_dist(dists, is_recurring)
    rho_comp = math.sqrt(max(1.0 - rho * rho, 0.0))

    net_profits = []
    ltv_cacs = []
    paybacks = []
    ltvs = []
    wc_list = []

    for _ in range(n):
        z1, z_ind = standard_normal_pair(rng)
        z2 = rho * z1 + rho_comp * z_ind
        u_conv = norm_cdf(z1)
        u_cac = norm_cdf(z2)
        u_gm = rng.next()
        u_4 = rng.next()

        conv = inv_triangular(u_conv, dists["conversion_rate"])
        cac = inv_triangular(u_cac, dists["cac"])
        gm = inv_triangular(u_gm, dists["gross_margin"])
        v4 = inv_triangular(u_4, d4)

        np_v, lc_v, pb_v, ltv_v, wc_v = compute_single(
            conv, cac, gm, v4, price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital
        )
        net_profits.append(np_v)
        ltv_cacs.append(lc_v)
        paybacks.append(pb_v)
        ltvs.append(ltv_v)
        wc_list.append(wc_v)

    base_profit, tornado = run_tornado(
        dists, price, leads, fixed_cost, is_recurring, receivables_days, cost_of_capital
    )

    summary = {
        "n_trials": n,
        "seed": seed,
        "is_recurring": is_recurring,
        "conv_cac_corr": round_to(rho, 3),
        "receivables_days": receivables_days,
        "prob_break_even_pct": round_to(sum(1 for x in net_profits if x > 0.0) / n * 100.0, 1),
        "prob_ltv_cac_ge_3_pct": round_to(sum(1 for x in ltv_cacs if x >= 3.0) / n * 100.0, 1),
        "base_deterministic_profit": round_to(base_profit, 2),
        "net_profit": pct_summary(net_profits),
        "ltv": pct_summary(ltvs),
        "ltv_cac": pct_summary(ltv_cacs),
        "payback_months": pct_summary(paybacks),
        "working_capital_tied": pct_summary(wc_list) if receivables_days > 0 else None,
        "top_risk_driver": tornado[0]["label"] if tornado else None,
        "tornado": tornado,
    }
    return summary, net_profits, tornado


def main():
    parser = argparse.ArgumentParser(
        description="Binova Business Simulator - Correlated Unit Economics Monte Carlo Engine (0-dep)"
    )
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--chart", default=None, help="Output SVG dashboard path")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    summary, net_profits, tornado = simulate(cfg)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    if args.chart:
        render_svg_dashboard(net_profits, summary, tornado, cfg, args.chart)

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
