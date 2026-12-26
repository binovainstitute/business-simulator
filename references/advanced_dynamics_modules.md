# Advanced Dynamics Modules (Conditional Load)

Activate only the modules relevant to the user's business model (see `references/execution_router_and_nocode.md`). Ground every module in Stage 0 World-State facts and label qualitative stress-tests transparently as `[ESTIMASI SINTETIS]`.

## Module 1: B2B Buying Committee (Multi-Stakeholder DMU)

**When to activate:** B2B SaaS, corporate training, agency retainers, enterprise services, or any offer requiring 2+ internal approvers.

Simulate a realistic **internal buying committee meeting without the vendor present** across 5 roles:

1. **End User:** Cares about daily ease of use, learning curve, and whether this adds extra admin work.
2. **Internal Champion:** Cares about KPI impact, speed to visible win, and personal credibility if the project succeeds or fails.
3. **Economic Buyer (CFO / Owner):** Cares about budget source, payback period, measurable ROI, and cost vs. hiring/status quo.
4. **IT / Legal / Security:** Cares about data privacy (e.g., local data protection rules / GDPR), integration effort, and vendor lock-in.
5. **Procurement:** Cares about vendor credibility, contract terms, tax compliance (PKP/faktur), payment terms (NET 30/60), and price concessions.

**Required Output:**
- **Internal Deal-Killers:** Top 3 objections raised behind closed doors.
- **Champion Enablement Asset:** The exact 1-page proof, pilot structure, or ROI calculator the champion needs to survive the committee meeting.

## Module 2: Competitive Counter-Move (Game Theory, Month 3 & Month 12)

**When to activate:** Crowded markets, easily replicable digital/AI products, or businesses dependent on third-party platforms (Meta, TikTok, OpenAI/Google APIs, marketplaces).

Inspired by multi-agent economic sandboxes (EconAgent; MALLES), stress-test **second-order reactions**:

- **Month 3 Shock (Fast Follower):** A local competitor copies your core positioning/angle or undercuts price by 30-40%. Does your offer still win, or does margin collapse?
- **Month 12 Shock (Incumbent / Platform Bundling):** A major incumbent or platform releases a "good enough" native/free version of your core feature, or ad CPMs rise 40%.
- **Moat Assessment:** Rate defensibility (`Weak / Moderate / Strong`) across Distribution Lock-in, Proprietary Data/Workflow, Switching Costs, and Brand/Community Trust.

## Module 3: Post-Purchase Retention & Churn Dynamics (Month 1-12)

**When to activate:** Subscriptions, SaaS, memberships, retainers, or repeat-purchase products.

Do not stop at first-purchase conversion. Simulate 3 lifecycle checkpoints for 3 representative converted personas (Bullseye ICP, Stretched Budget Buyer, Time-Poor Buyer):

1. **Day 1-7 (Onboarding Friction):** Where do they get stuck before reaching the first "Aha Moment"?
2. **Month 1 (Buyer's Remorse vs. Habit Formation):** Does real usage match the sales promise? What triggers early refund or cancellation?
3. **Month 3-12 (Habit Decay & Renewal Objection):** When the initial novelty fades or renewal hits, why do they stay vs. churn?

**For Existing Businesses with Transaction History (RFM data):**
- Recommend or run a **BG/NBD (Buy 'Til You Die)** survival and CLV audit (Fader, Hardie, & Lee 2005; `pymc-labs/pymc-marketing`) to separate genuinely churned customers from slow repeat buyers.

## Module 4: Channel-Model Fit & Unit Economics Stress-Test

**When to activate:** Always run at least a Bear/Base/Bull check in Stage 3.5; run `scripts/unit_economics_monte_carlo.py` in Full Python Engine Mode.

Audit whether the winning offer can survive real customer acquisition economics:

1. **Channel Friction Audit:** Test the top 2 acquisition channels (e.g., Meta/TikTok Ads, Organic Content/Threads, Marketplace, Cold Outbound, B2B Partnerships) for hook clarity, landing-page trust friction, and realistic CPC/CPL/CAC benchmarks from Stage 0.
2. **Unit Economics & Risk Simulation:**
   - **Full Python Mode:** Run `scripts/unit_economics_monte_carlo.py` (10,000 trials) using triangular/beta/lognormal distributions anchored to Stage 0 base rates + Stage 3 discounted conversion. Output **P10 / P50 / P90 Net Profit**, **Break-Even Probability %**, **LTV:CAC distribution**, and the **Tornado Sensitivity Chart** identifying the #1 variable that breaks cash flow.
   - **No-Code Mode:** Compute the Bear / Base / Bull sensitivity table from `references/execution_router_and_nocode.md` and identify the single most dangerous break-even variable.
