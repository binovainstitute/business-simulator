#!/usr/bin/env python3
"""
Binova Business Simulator - Semantic Similarity Rating (SSR) & Sweet-Spot Engine
100% Python Standard Library (0 external dependencies).

Clean-room implementation inspired by:
- Semantic Similarity Rating (Eq. 7-9, Maier et al., 2025, arXiv:2510.08338)
- Dual-Response None Choice-Based Conjoint (Brazell et al., 2006; Eggers et al., 2022)
- Purchase Intent-to-Action Calibration (Morwitz, Steckel, & Gupta, 2007)

License: Apache-2.0 (code) | Binova Institute (https://binovainstitute.com)

Usage:
    python3 ssr_and_sweetspot_engine.py --input data.json --output results.json [--lang auto|id|en] [--intent-discount 0.35] [--chart out.svg]
"""

import argparse
import json
import math
import re
from collections import Counter, defaultdict

REFERENCE_SETS_EN = {
    "set1": [
        "It is very unlikely that I would buy this product.",
        "It is rather unlikely that I would buy this product.",
        "I am not sure whether I would buy this product or not.",
        "It is rather likely that I would buy this product.",
        "It is very likely that I would buy this product.",
    ],
    "set2": [
        "I would definitely not pay for this service.",
        "I probably would not pay for this service.",
        "I might or might not pay for this service.",
        "I would probably pay for this service.",
        "I would definitely pay for this service.",
    ],
    "set3": [
        "No, I have no interest in purchasing this and would skip it.",
        "I doubt I would buy this; I am mostly skeptical.",
        "I am on the fence and might try it, but I am undecided about paying.",
        "This sounds useful and I would likely subscribe to it.",
        "This is an easy yes and I will definitely subscribe.",
    ],
    "set4": [
        "Purchase is completely improbable; I do not want this.",
        "Purchase is unlikely because I do not see enough value.",
        "I am indifferent or uncertain about whether to purchase.",
        "Purchase is probable if it works as described.",
        "Purchase is highly probable; I really want to buy it.",
    ],
    "set5": [
        "I would pass on this and never subscribe.",
        "I am unlikely to convert to a paid plan.",
        "Maybe I would try it, depends on how it performs.",
        "I would happily pay for this after trying it.",
        "I am very likely to sign up and pay immediately.",
    ],
    "set6": [
        "Strongly unlikely to purchase.",
        "Unlikely to purchase.",
        "Neither likely nor unlikely to purchase.",
        "Likely to purchase.",
        "Strongly likely to purchase.",
    ],
}

REFERENCE_SETS_ID = {
    "set1": [
        "Sangat kecil kemungkinan saya akan membeli produk ini.",
        "Agak kecil kemungkinan saya akan membeli produk ini.",
        "Saya belum yakin apakah akan membeli produk ini atau tidak.",
        "Cukup besar kemungkinan saya akan membeli produk ini.",
        "Sangat besar kemungkinan saya akan membeli produk ini.",
    ],
    "set2": [
        "Saya pasti tidak akan membayar untuk layanan ini.",
        "Saya kemungkinan besar tidak akan membayar untuk layanan ini.",
        "Saya mungkin membayar atau mungkin tidak untuk layanan ini.",
        "Saya kemungkinan besar akan membayar untuk layanan ini.",
        "Saya pasti akan membayar untuk layanan ini.",
    ],
    "set3": [
        "Tidak, saya tidak tertarik membeli ini dan akan melewatinya.",
        "Saya ragu akan membeli ini; saya masih sangat skeptis.",
        "Saya masih di tengah, mungkin coba dulu tapi belum yakin bayar.",
        "Ini terdengar berguna dan saya kemungkinan akan berlangganan.",
        "Ini keputusan mudah, saya pasti akan langsung berlangganan.",
    ],
    "set4": [
        "Pembelian sangat tidak mungkin karena saya tidak butuh ini.",
        "Pembelian kecil kemungkinannya karena nilainya belum terasa.",
        "Saya biasa saja dan masih ragu untuk membeli atau tidak.",
        "Pembelian cukup mungkin jika hasilnya sesuai janji.",
        "Pembelian sangat mungkin karena saya benar-benar ingin beli.",
    ],
    "set5": [
        "Saya akan lewatkan ini dan tidak akan pernah langganan.",
        "Kecil kemungkinan saya beralih ke paket berbayar.",
        "Mungkin saya coba gratis dulu, tergantung performanya.",
        "Saya dengan senang hati akan bayar setelah mencobanya.",
        "Sangat mungkin saya langsung daftar dan bayar hari ini.",
    ],
    "set6": [
        "Sangat tidak mungkin membeli.",
        "Tidak mungkin membeli.",
        "Ragu-ragu antara membeli atau tidak.",
        "Mungkin membeli.",
        "Sangat mungkin membeli.",
    ],
}

ID_MARKERS = {
    "saya", "aku", "tidak", "nggak", "gak", "akan", "beli", "membeli",
    "harga", "mahal", "murah", "coba", "langganan", "berlangganan", "produk",
    "layanan", "cocok", "tertarik", "ragu", "pasti", "mungkin", "gratis",
    "bayar", "membayar", "butuh", "kalau", "karena", "untuk", "dengan", "yang",
}


def round_to(val, digits=0):
    f = 10.0 ** digits
    r = math.floor(abs(val) * f + 0.5 + 1e-12) / f
    return -r if val < 0 and r != 0.0 else r


def detect_language(texts):
    id_hits = 0
    total_tokens = 0
    for t in texts:
        tokens = re.findall(r"[a-z]+", t.lower())
        total_tokens += len(tokens)
        id_hits += sum(1 for tok in tokens if tok in ID_MARKERS)
    if total_tokens == 0:
        return "en"
    return "id" if (id_hits / total_tokens) >= 0.08 else "en"


def extract_features(text):
    clean = re.sub(r"[^\w\s]", " ", text.lower())
    words = [w for w in clean.split() if w]
    feats = Counter()
    # Word 1..3 grams
    n_words = len(words)
    for n in (1, 2, 3):
        for i in range(n_words - n + 1):
            feats["w:" + " ".join(words[i : i + n])] += 1
    # Char_wb 3..5 grams
    for w in words:
        padded = f" {w} "
        lw = len(padded)
        for n in (3, 4, 5):
            if lw >= n:
                for i in range(lw - n + 1):
                    feats["c:" + padded[i : i + n]] += 1
    return feats


def build_tfidf_vectors(corpus):
    n_docs = len(corpus)
    doc_feats = [extract_features(doc) for doc in corpus]
    df = Counter()
    for f in doc_feats:
        for term in f:
            df[term] += 1

    idf = {term: math.log((1.0 + n_docs) / (1.0 + count)) + 1.0 for term, count in df.items()}

    vectors = []
    for f in doc_feats:
        vec = {}
        norm_sq = 0.0
        for term, tf in f.items():
            w = (1.0 + math.log(tf)) * idf[term]
            vec[term] = w
            norm_sq += w * w
        norm = math.sqrt(norm_sq)
        if norm > 0.0:
            inv = 1.0 / norm
            vec = {t: v * inv for t, v in vec.items()}
        vectors.append(vec)
    return vectors


def dot_sparse(v1, v2):
    if len(v1) > len(v2):
        v1, v2 = v2, v1
    return sum(val * v2.get(k, 0.0) for k, val in v1.items())


def compute_ssr(texts, lang="auto", temperature=1.0, epsilon=0.0):
    resolved_lang = detect_language(texts) if lang == "auto" else lang
    ref_sets = REFERENCE_SETS_ID if resolved_lang == "id" else REFERENCE_SETS_EN

    all_anchors = [s for anchors in ref_sets.values() for s in anchors]
    corpus = list(texts) + all_anchors
    vectors = build_tfidf_vectors(corpus)

    n_resp = len(texts)
    resp_vecs = vectors[:n_resp]
    anc_vecs_all = vectors[n_resp:]

    n_sets = len(ref_sets)
    mean_pmfs = [[0.0] * 5 for _ in range(n_resp)]

    offset = 0
    for _ in ref_sets:
        anc_vecs = anc_vecs_all[offset : offset + 5]
        offset += 5
        for i, rv in enumerate(resp_vecs):
            sims = [dot_sparse(rv, av) for av in anc_vecs]
            min_s = min(sims)
            shifted = [
                (s - min_s) + (epsilon if s == min_s and epsilon > 0.0 else 0.0)
                for s in sims
            ]
            s_sum = sum(shifted)
            if s_sum > 0.0:
                pmf = [x / s_sum for x in shifted]
            else:
                pmf = [0.2] * 5
            if temperature != 1.0:
                scaled = [math.pow(max(p, 1e-12), 1.0 / temperature) for p in pmf]
                sc_sum = sum(scaled)
                pmf = [p / sc_sum for p in scaled]
            for k in range(5):
                mean_pmfs[i][k] += pmf[k] / n_sets

    expected = [sum((k + 1) * pmf[k] for k in range(5)) for pmf in mean_pmfs]
    p45 = [pmf[3] + pmf[4] for pmf in mean_pmfs]
    return mean_pmfs, expected, p45, resolved_lang


def ks_similarity(pmf_a, pmf_b):
    ca, cb, max_diff = 0.0, 0.0, 0.0
    for a, b in zip(pmf_a, pmf_b):
        ca += a
        cb += b
        d = abs(ca - cb)
        if d > max_diff:
            max_diff = d
    return float(1.0 - max_diff)


def pearson_corr(xs, ys):
    n = len(xs)
    if n < 2:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if dx <= 1e-12 or dy <= 1e-12:
        return 0.0
    return float(num / (dx * dy))


def esc_xml(s):
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_svg_4panel(records, variant_summary, variants_meta, cfg, chart_path):
    width, height = 1200, 820
    title = cfg.get("title", "Business Simulator")
    curr_sym = cfg.get("currency_symbol", "$")
    curr_div = float(cfg.get("currency_divisor", 1.0))
    curr_unit = cfg.get("currency_unit_label", curr_sym)
    v_keys = [k for k in variants_meta if k in variant_summary]
    if not v_keys:
        return

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" style="font-family:system-ui,-apple-system,sans-serif;background:#ffffff;">',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
        f'<text x="600" y="38" text-anchor="middle" font-size="20" font-weight="700" fill="#0f172a">{esc_xml(title)} - Sweet-Spot Optimization (Offer x Pricing x Persona)</text>',
        '<text x="600" y="58" text-anchor="middle" font-size="12" fill="#475569">Dual-Response Conjoint, Bilingual SSR &amp; Morwitz Calibrated Revenue | Binova Business Simulator</text>',
    ]

    def panel_box(px, py, pw, ph, heading):
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{px+18}" y="{py+26}" font-size="14" font-weight="700" fill="#0f172a">{esc_xml(heading)}</text>')

    # Panel A: Raw FLR vs Dual-Response Buy vs SSR P(4-5)
    px, py, pw, ph = 30, 80, 555, 340
    panel_box(px, py, pw, ph, "A. Conversion Intent: Raw FLR vs Dual-Response vs SSR (%)")
    max_pct = max(
        [variant_summary[k]["flr_t2b_pct"] for k in v_keys]
        + [variant_summary[k]["dual_response_buy_pct"] for k in v_keys]
        + [variant_summary[k]["ssr_t2b_pct"] for k in v_keys]
        + [10.0]
    ) * 1.25
    chart_x, chart_y, chart_w, chart_h = px + 50, py + 55, pw - 75, ph - 115
    parts.append(f'<line x1="{chart_x}" y1="{chart_y+chart_h}" x2="{chart_x+chart_w}" y2="{chart_y+chart_h}" stroke="#94a3b8"/>')
    group_w = chart_w / max(len(v_keys), 1)
    bw = min(28, group_w * 0.24)
    colors = ["#0ea5e9", "#6366f1", "#10b981"]
    metrics = ["flr_t2b_pct", "dual_response_buy_pct", "ssr_t2b_pct"]
    for i, k in enumerate(v_keys):
        cx = chart_x + group_w * (i + 0.5)
        lbl = variants_meta[k].get("label", k).replace("\n", " ")[:18]
        parts.append(f'<text x="{cx:.1f}" y="{chart_y+chart_h+18}" text-anchor="middle" font-size="10.5" fill="#334155">{esc_xml(lbl)}</text>')
        for j, m in enumerate(metrics):
            val = variant_summary[k][m]
            bh = (val / max_pct) * chart_h
            bx = cx + (j - 1) * (bw + 3) - bw / 2
            by = chart_y + chart_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{colors[j]}"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-4:.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="{colors[j]}">{val:.0f}%</text>')
    # Legend A
    lx = px + 50
    for idx, (col, name) in enumerate(zip(colors, ["FLR Top-2-Box", "Dual-Response Buy", "SSR P(4-5)"])):
        parts.append(f'<rect x="{lx + idx*155}" y="{py+ph-24}" width="10" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx + idx*155 + 15}" y="{py+ph-15}" font-size="10.5" fill="#334155">{name}</text>')

    # Panel B: Calibrated Expected Revenue per 100 Leads
    px, py, pw, ph = 615, 80, 555, 340
    panel_box(px, py, pw, ph, f"B. Calibrated Expected Revenue / 100 Leads ({curr_unit})")
    rev_all = [variant_summary[k]["exp_rev_100_calibrated"] / curr_div for k in v_keys]
    rev_pri = [variant_summary[k]["priority_exp_rev_100_calibrated"] / curr_div for k in v_keys]
    max_rev = max(rev_all + rev_pri + [1.0]) * 1.25
    chart_x, chart_y, chart_w, chart_h = px + 55, py + 55, pw - 80, ph - 115
    parts.append(f'<line x1="{chart_x}" y1="{chart_y+chart_h}" x2="{chart_x+chart_w}" y2="{chart_y+chart_h}" stroke="#94a3b8"/>')
    group_w = chart_w / max(len(v_keys), 1)
    bw = min(36, group_w * 0.34)
    for i, k in enumerate(v_keys):
        cx = chart_x + group_w * (i + 0.5)
        lbl = variants_meta[k].get("label", k).replace("\n", " ")[:18]
        parts.append(f'<text x="{cx:.1f}" y="{chart_y+chart_h+18}" text-anchor="middle" font-size="10.5" fill="#334155">{esc_xml(lbl)}</text>')
        for j, (val, col) in enumerate([(rev_all[i], "#4f46e5"), (rev_pri[i], "#d97706")]):
            bh = (val / max_rev) * chart_h
            bx = cx + (j - 0.5) * (bw + 4) - bw / 2
            by = chart_y + chart_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{col}"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-4:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{col}">{esc_xml(curr_sym)}{val:.2f}</text>')
    parts.append(f'<rect x="{px+55}" y="{py+ph-24}" width="10" height="10" rx="2" fill="#4f46e5"/>')
    parts.append(f'<text x="{px+70}" y="{py+ph-15}" font-size="10.5" fill="#334155">All Leads (Calibrated)</text>')
    parts.append(f'<rect x="{px+235}" y="{py+ph-24}" width="10" height="10" rx="2" fill="#d97706"/>')
    parts.append(f'<text x="{px+250}" y="{py+ph-15}" font-size="10.5" fill="#334155">Priority Segment (Calibrated)</text>')

    # Panel C: Priority vs Non-Priority Dual-Response Elasticity
    px, py, pw, ph = 30, 445, 555, 345
    panel_box(px, py, pw, ph, "C. Dual-Response Buy % by Segment (Price Elasticity)")
    chart_x, chart_y, chart_w, chart_h = px + 50, py + 55, pw - 75, ph - 115
    parts.append(f'<line x1="{chart_x}" y1="{chart_y+chart_h}" x2="{chart_x+chart_w}" y2="{chart_y+chart_h}" stroke="#94a3b8"/>')
    pri_pts, non_pts = [], []
    step_x = chart_w / max(len(v_keys) - 1, 1)
    for i, k in enumerate(v_keys):
        cx = chart_x + (i * step_x if len(v_keys) > 1 else chart_w / 2)
        pv = variant_summary[k]["priority_dual_buy_pct"]
        nv = variant_summary[k]["non_priority_dual_buy_pct"]
        py_p = chart_y + chart_h - (pv / 100.0) * chart_h
        py_n = chart_y + chart_h - (nv / 100.0) * chart_h
        pri_pts.append((cx, py_p, pv))
        non_pts.append((cx, py_n, nv))
        lbl = variants_meta[k].get("label", k).replace("\n", " ")[:18]
        parts.append(f'<text x="{cx:.1f}" y="{chart_y+chart_h+18}" text-anchor="middle" font-size="10.5" fill="#334155">{esc_xml(lbl)}</text>')
    if len(pri_pts) >= 2:
        p_str = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pri_pts)
        n_str = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in non_pts)
        parts.append(f'<polyline fill="none" stroke="#0f766e" stroke-width="2.5" points="{p_str}"/>')
        parts.append(f'<polyline fill="none" stroke="#0284c7" stroke-width="2.5" stroke-dasharray="6,4" points="{n_str}"/>')
    for x, y, v in pri_pts:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#0f766e"/>')
        parts.append(f'<text x="{x:.1f}" y="{y-9:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#0f766e">{v:.0f}%</text>')
    for x, y, v in non_pts:
        parts.append(f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="#0284c7"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+16:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#0284c7">{v:.0f}%</text>')
    parts.append(f'<circle cx="{px+55}" cy="{py+ph-20}" r="4.5" fill="#0f766e"/>')
    parts.append(f'<text x="{px+66}" y="{py+ph-16}" font-size="10.5" fill="#334155">Priority Segment</text>')
    parts.append(f'<rect x="{px+205}" y="{py+ph-24}" width="9" height="9" fill="#0284c7"/>')
    parts.append(f'<text x="{px+220}" y="{py+ph-16}" font-size="10.5" fill="#334155">Non-Priority Segment</text>')

    # Panel D: Persona Sweet-Spot Heatmap
    px, py, pw, ph = 615, 445, 555, 345
    best_v = cfg.get("heatmap_variant")
    if not best_v or best_v not in variant_summary:
        best_v = max(v_keys, key=lambda k: variant_summary[k]["exp_rev_100_calibrated"])
    panel_box(px, py, pw, ph, f"D. Persona Sweet-Spot Heatmap ({best_v}) - Dual Buy %")
    sub = [r for r in records if r.get("variant") == best_v]
    tiers = []
    for r in sub:
        t = r.get("income_tier", "All Tiers")
        if t not in tiers:
            tiers.append(t)
    cols = [False, True]
    col_labels = ["Non-Priority", "Priority Segment"]
    gx, gy, gw, gh = px + 145, py + 70, pw - 170, ph - 105
    row_h = gh / max(len(tiers), 1)
    col_w = gw / 2.0
    for ci, cl in enumerate(col_labels):
        parts.append(f'<text x="{gx + col_w*(ci+0.5):.1f}" y="{gy-12}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">{cl}</text>')
    for ri, tier in enumerate(tiers):
        ry = gy + ri * row_h
        parts.append(f'<text x="{gx-10}" y="{ry+row_h/2+4:.1f}" text-anchor="end" font-size="10.5" fill="#334155">{esc_xml(tier[:20])}</text>')
        for ci, c_val in enumerate(cols):
            cell = [r for r in sub if r.get("income_tier", "All Tiers") == tier and bool(r.get("priority_segment", True)) == c_val]
            n_c = len(cell)
            if n_c > 0:
                buy_pct = sum(1 for r in cell if r["flr"] >= 4 and r.get("buy_gate", True)) / n_c * 100.0
                flr_avg = sum(r["flr"] for r in cell) / n_c
            else:
                buy_pct, flr_avg = 0.0, 0.0
            # Color gradient from soft slate to deep teal
            if buy_pct >= 60:
                fill, fg = "#0f766e", "#ffffff"
            elif buy_pct >= 35:
                fill, fg = "#14b8a6", "#ffffff"
            elif buy_pct > 0:
                fill, fg = "#ccfbf1", "#0f172a"
            else:
                fill, fg = "#f1f5f9", "#64748b"
            cx = gx + ci * col_w
            parts.append(f'<rect x="{cx+3:.1f}" y="{ry+3:.1f}" width="{col_w-6:.1f}" height="{row_h-6:.1f}" rx="6" fill="{fill}" stroke="#cbd5e1"/>')
            parts.append(f'<text x="{cx+col_w/2:.1f}" y="{ry+row_h/2-3:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{fg}">{buy_pct:.0f}% buy</text>')
            parts.append(f'<text x="{cx+col_w/2:.1f}" y="{ry+row_h/2+13:.1f}" text-anchor="middle" font-size="10" fill="{fg}">(FLR={flr_avg:.2f}, n={n_c})</text>')

    parts.append("</svg>")
    with open(chart_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def analyze(cfg, lang="auto", intent_discount=None, temperature=1.0, epsilon=0.0):
    records = [dict(r) for r in cfg["records"]]
    variants_meta = cfg.get("variants", {"Default": {"label": "Default", "price": 0}})
    discount = float(
        intent_discount if intent_discount is not None else cfg.get("intent_discount", 0.35)
    )
    texts = [r.get("text", r.get("response", "")) for r in records]
    pmfs, expected, p45, resolved_lang = compute_ssr(
        texts, lang=lang, temperature=temperature, epsilon=epsilon
    )

    default_v = next(iter(variants_meta.keys()))
    for i, r in enumerate(records):
        r["ssr_pmf"] = [round_to(x, 4) for x in pmfs[i]]
        r["ssr_mean"] = round_to(expected[i], 2)
        r["ssr_p45"] = round_to(p45[i], 4)
        if "variant" not in r:
            r["variant"] = default_v
        if "buy_gate" not in r:
            r["buy_gate"] = True

    variant_summary = {}
    for v_key, meta in variants_meta.items():
        sub = [(idx, r) for idx, r in enumerate(records) if r["variant"] == v_key]
        if not sub:
            continue
        n = len(sub)
        price = float(meta.get("price", 0.0))
        flrs = [float(r["flr"]) for _, r in sub]
        ssr_means = [float(r["ssr_mean"]) for _, r in sub]
        ssr_p45s = [float(r["ssr_p45"]) for _, r in sub]

        flr_t2b = sum(1 for x in flrs if x >= 4) / n
        dual_buy = sum(1 for _, r in sub if r["flr"] >= 4 and bool(r.get("buy_gate", True))) / n
        no_buy_opt_out = sum(1 for _, r in sub if not bool(r.get("buy_gate", True))) / n
        cal_conv = dual_buy * discount
        ssr_t2b = sum(ssr_p45s) / n

        flr_pmf = [sum(1 for x in flrs if int(round_to(x)) == k) / n for k in (1, 2, 3, 4, 5)]
        sub_pmf = [sum(pmfs[idx][k] for idx, _ in sub) / n for k in range(5)]

        pri = [r for _, r in sub if bool(r.get("priority_segment", True))]
        non = [r for _, r in sub if not bool(r.get("priority_segment", True))]
        pri_flr = (sum(1 for r in pri if r["flr"] >= 4) / len(pri)) if pri else flr_t2b
        non_flr = (sum(1 for r in non if r["flr"] >= 4) / len(non)) if non else flr_t2b
        pri_dual = (
            sum(1 for r in pri if r["flr"] >= 4 and bool(r.get("buy_gate", True))) / len(pri)
            if pri
            else dual_buy
        )
        non_dual = (
            sum(1 for r in non if r["flr"] >= 4 and bool(r.get("buy_gate", True))) / len(non)
            if non
            else dual_buy
        )

        variant_summary[v_key] = {
            "n": n,
            "price": price,
            "lang_used": resolved_lang,
            "intent_discount_applied": round_to(discount, 4),
            "flr_mean": round_to(sum(flrs) / n, 2),
            "flr_t2b_pct": round_to(flr_t2b * 100.0, 1),
            "dual_response_buy_pct": round_to(dual_buy * 100.0, 1),
            "no_buy_opt_out_pct": round_to(no_buy_opt_out * 100.0, 1),
            "calibrated_conv_pct": round_to(cal_conv * 100.0, 2),
            "ssr_mean": round_to(sum(ssr_means) / n, 2),
            "ssr_t2b_pct": round_to(ssr_t2b * 100.0, 1),
            "ks_similarity_flr_vs_ssr": round_to(ks_similarity(flr_pmf, sub_pmf), 3),
            "pearson_flr_vs_ssr": round_to(pearson_corr(flrs, ssr_means), 3),
            "exp_rev_100_raw": round_to(flr_t2b * 100.0 * price, 2),
            "exp_rev_100_dual": round_to(dual_buy * 100.0 * price, 2),
            "exp_rev_100_calibrated": round_to(cal_conv * 100.0 * price, 2),
            "priority_flr_t2b_pct": round_to(pri_flr * 100.0, 1),
            "non_priority_flr_t2b_pct": round_to(non_flr * 100.0, 1),
            "priority_dual_buy_pct": round_to(pri_dual * 100.0, 1),
            "non_priority_dual_buy_pct": round_to(non_dual * 100.0, 1),
            "priority_exp_rev_100_calibrated": round_to(pri_dual * discount * 100.0 * price, 2),
        }

    return {
        "meta": {
            "lang_resolved": resolved_lang,
            "intent_discount": round_to(discount, 4),
            "n_records": len(records),
        },
        "variants": variant_summary,
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Binova Business Simulator - Bilingual SSR & Dual-Response Sweet-Spot Engine (0-dep)"
    )
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--lang", choices=["auto", "id", "en"], default="auto")
    parser.add_argument("--intent-discount", type=float, default=None)
    parser.add_argument("--chart", default=None, help="Output SVG chart path")
    parser.add_argument("--temperature", type=float, default=1.0)
    parser.add_argument("--epsilon", type=float, default=0.0)
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    result = analyze(
        cfg,
        lang=args.lang,
        intent_discount=args.intent_discount,
        temperature=args.temperature,
        epsilon=args.epsilon,
    )

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    if args.chart and len(result["variants"]) >= 1:
        render_svg_4panel(
            result["records"],
            result["variants"],
            cfg.get("variants", {"Default": {"label": "Default", "price": 0}}),
            cfg,
            args.chart,
        )

    print(json.dumps(result["variants"], indent=2))


if __name__ == "__main__":
    main()
