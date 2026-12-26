# Local Market Priors (Indonesia / SEA) and Anti-Sycophancy Guardrails

Benchmark datasets like Twin-2K-500 skew heavily toward U.S. consumers. Use these priors whenever simulating Indonesian or Southeast Asian markets, and apply the anti-bias rules to all markets.

## 1. Indonesia & SEA Behavioral Priors

Ground persona income, friction, and payment expectations in realistic local tiers:

### A. Consumer (B2C) & Prosumer Segments

- **Income & Price Sensitivity by City Tier:**
  - **Tier 1 (Jabodetabek, Surabaya, Bandung, Bali expat/affluent hubs):** Higher willingness to pay for time-saving convenience and status, but high subscription fatigue and strong comparison shopping.
  - **Tier 2-3 Cities:** Very high price elasticity; strong preference for one-time payments, pay-as-you-go, or low-ticket bundles over auto-renewing USD/IDR subscriptions.
- **Payment Friction:** Auto-renewing credit card subscriptions create sharp drop-offs outside top-decile urban segments. QRIS, Virtual Account (VA), e-wallets (GoPay/OVO/Dana/ShopeePay), PayLater/installments, or COD (for physical goods) materially lift conversion.
- **Trust Friction:** High skepticism toward unknown brands or "too good to be true" AI/online claims. Buyers look for local social proof (peer recommendations, WhatsApp community proof, recognizable creator/institution backing, transparent refund/trial terms).

### B. UMKM / SMB Segments

- **Cash-Flow First:** Owners evaluate tools on immediate weekly cash-flow impact ("does this bring orders or save staff hours this month?"), not abstract 12-month ROI decks.
- **WhatsApp-Centric Workflow:** Any software requiring complex desktop setup, English-only onboarding, or abandoning WhatsApp/Excel faces severe adoption friction unless onboarding is done-for-you or guided.

### C. B2B / Corporate Segments

- **Multi-Layer Approval:** Even when an end-user or manager loves a product, deals stall at Finance/CFO (budget cycle & ROI proof), IT/Legal (data security and local data privacy compliance), and Procurement (vendor registration, NPWP/PKP/faktur pajak, NET 30-60 payment terms).
- **Relationship & Risk Aversion:** Enterprise buyers fear career risk from picking an unproven vendor. Pilot projects, local case studies, and SLA guarantees matter more than feature lists.

## 2. Mandatory Anti-Sycophancy & Dual-Response Rules

1. **Mandatory Dual-Response None (Brazell et al. 2006; Marketing Letters 2025):**
   - In Stage 3 conjoint, never force personas to buy. Always separate **preference** ("Which variant is best?") from **real purchase** ("Given your budget and current free/manual workaround, would you actually pay today or stick with No-Buy?").
2. **Intent-to-Action Discount Factors (Morwitz et al. 2007):**
   - Synthetic Top-2-Box (4-5) scores reflect stated intent, not checkout reality. Always report both **Raw Synthetic Intent %** and **Calibrated Realistic Conversion %** using conservative multipliers:
     - **0-to-1 New Product / Cold Traffic:** Multiply raw synthetic buy intent by **0.20x - 0.35x** (high friction, zero brand trust).
     - **0-to-1 New Product / Warm Waitlist or Audience:** Multiply by **0.35x - 0.55x**.
     - **Existing Product / Offer or Pricing Tweak:** Multiply by **0.55x - 0.75x** (anchor directly to actual historical conversion rate when available).
   - State the applied discount factor explicitly and tag it `[ASUMSI]`.
3. **Mandatory Red-Team / Devil's Advocate Pass:**
   - Before finalizing Stage 3-4 recommendations, run a concise **Red-Team Critique** from the perspective of a skeptical investor or rival operator tasked with breaking the thesis. Attack the 3 weakest assumptions (e.g., hidden CAC, easy replication, onboarding drop-off, churn cliff).
4. **Status-Quo Inertia Rule:**
   - Every persona must have an explicit **current workaround** (e.g., "free Excel sheet + admin WA", "ChatGPT free tier", "doing nothing") and a **switching cost** (time, learning curve, social risk). A persona cannot score 4 or 5 unless the new offer clearly beats their status quo after switching costs.
