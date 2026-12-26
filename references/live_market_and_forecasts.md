# Stage 0: Live Market Nowcast, Credible Forecasts, and World-State Injection

Ground every simulation in today's real market before building personas. Research (Halawi et al. 2024; Schoenegger & Tetlock 2024; ForecastBench) proves that retrieval-grounded forecasting with human expert baselines outperforms static LLM memory and curbs LLM optimism bias.

## 1. Three-Layer Grounding Protocol

Run focused web searches (or use user-supplied real business data) to populate three layers before Stage 1:

### Layer A: Market Nowcast (Today's Reality)

1. **Active Competitor & Pricing Matrix:** Find 3-5 direct competitors plus the dominant **free/manual incumbent** (e.g., Excel, WhatsApp, manual agency, free tier). Record exact current prices, billing cycles, and core positioning.
2. **Real Voice of Customer (VoC):** Extract 5-8 recurring complaints, praise patterns, or switching triggers from real reviews (marketplace reviews, App/Play Store, Reddit/X/Threads, G2/Trustpilot, or user-provided CRM/support tickets).
3. **Current Macro & Regulatory Constraints:** Check live purchasing power signals, relevant regulations, platform policies (e.g., Meta/TikTok/Google policy or API limits), or tax/compliance rules affecting the category.

### Layer B: Credible 1-to-5-Year Forecast & Reference Class Base Rates

Anchor macro direction and base rates using tiered sources:

- **Tier 1 (Institutional & Macro Research):** Bank Indonesia, BPS, World Bank, IMF, McKinsey, BCG, Bain, Gartner (Hype Cycle), Google-Temasek-Bain (e-Conomy SEA), Statista.
- **Tier 2 (Regional & Industry Market Research):** Katadata Insight Center, Populix, Jakpat, Momentum Works, relevant industry associations, public SaaS/ecommerce benchmark reports (e.g., OpenView, ChartMogul, ProfitWell).
- **Tier 3 (Domain Practitioners & Operators):** Named vertical analysts, experienced operators, and sector-specific investors.

Extract **Reference Class Base Rates** (Flyvbjerg outside view) for the business model:
- Typical conversion rate band for the category and channel.
- Typical CAC range and gross margin band.
- Typical monthly churn or repeat-purchase rate.

### Layer C: Anti-Hype Superforecasting Filter

To prevent LLM acquiescence bias (Schoenegger & Tetlock 2024), tag every trend or forecast with:

1. **Time Horizon:** `1-Year` (tactical) / `3-Year` (structural) / `5-Year` (macro).
2. **Source Tier:** `Tier 1` / `Tier 2` / `Tier 3` (with clickable source URL when retrieved via web search).
3. **Clashing Causal Forces:** List both the **Tailwind** (why adoption accelerates) and the **Contrarian Headwind** (what happens if adoption is delayed 2 years, a big tech incumbent bundles it for free, or budgets tighten).

## 2. World-State Injection into Personas

Never leave Stage 0 research sitting passively in a header. Inject a compact **5-line World-State Brief** directly into the context of every synthetic persona in Stages 1-4:

- **Known Incumbent & Anchor Price:** What personas currently use and pay today.
- **Top 2 Market Frustrations (VoC):** Real frustrations personas have already experienced.
- **Macro Wallet Mood:** Current spending caution or budget pressure in their segment.
- **Trust Environment:** Recent scams, AI fatigue, or platform skepticism affecting buyer caution.
- **Expected Competitor Alternative:** The easiest substitute a persona will mention if the offer feels overpriced.

## 3. Existing Business Fast-Track (Track 2)

If the user is reviewing an **existing operating business**, prioritize real internal metrics over web averages:

- Request or ingest: current pricing/packaging, monthly traffic/leads, checkout or sales close rate, CAC by channel, gross margin, churn/retention, and top 5 actual customer objections or refund reasons.
- Tag all user-supplied historical figures as `[DATA RIIL]` and use Stage 0 web search solely to benchmark competitors, macro headwinds, and expansion threats.
