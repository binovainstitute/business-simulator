# Verified Papers, Accuracy Benchmarks, and Open-Source Repositories

Use this reference when explaining methodology, choosing external Python packages for local execution, or citing empirical benchmarks.

## Ranked Framework Matrix (Highest Validated Accuracy First)

1. **Doubly Robust AIPW Calibration for LLM Consumer Panels** (Tigre and Souto, June 2026)
   - Paper: https://arxiv.org/abs/2609.13148
   - Validated accuracy: 100% trust/correct/abandon decision-rule accuracy (180/180 controlled simulations); 83-94% bias reduction on Twin-2K-500 pricing (172,884 paired human + GPT-4.1-mini responses); 92.9-99.6% bias reduction on ANES.
   - Data required: Synthetic LLM panel + small real human calibration sample (n = 50-300).
   - Best fit stage: Business Model Fit (Pricing) and Product-Market Fit calibration.

2. **Prediction-Powered Inference (PPI / PPI++ / Mixed Subjects Design)** (Angelopoulos et al., UC Berkeley)
   - GitHub: https://github.com/aangelopoulos/ppi_py
   - Paper (Imputed Covariates): https://arxiv.org/abs/2501.18577
   - Validated property: Provably valid confidence intervals combining large unlabeled LLM predictions with small gold-standard human samples.
   - Best fit stage: Statistical calibration for survey means, regression, and pricing experiments.

3. **Semantic Similarity Rating (SSR)** (Maier et al., PyMC Labs and Colgate-Palmolive, Oct 2025)
   - Paper: https://arxiv.org/abs/2510.08338
   - GitHub: https://github.com/pymc-labs/semantic-similarity-rating
   - Validated accuracy (Zero-Shot): 90.2-90.6% of human test-retest ranking reliability (up to 92.4% on best anchor set), 0.80-0.88 KS distributional similarity across 57 real personal care concept surveys (9,300 human respondents). Outperformed LightGBM trained on real survey data (64.6%).
   - Caveats: Mirrors age, income, and price tier well; does NOT reliably replicate gender, region, or ethnicity.
   - Best fit stage: Highest-accuracy **zero-shot** Product-Market Fit concept screening.

4. **Generative Agent Simulations of 1,000 People** (Park et al., Stanford and Google DeepMind, Nov 2024)
   - Paper: https://huggingface.co/papers/2411.10109
   - Summary: https://hai.stanford.edu/policy/simulating-human-behavior-with-ai-agents
   - GitHub: https://github.com/joonspk-research/genagents
   - Validated accuracy: Replicates real individuals' General Social Survey responses 85% as accurately as the same humans replicate themselves two weeks later (N = 1,052), with reduced demographic stereotyping.
   - Best fit stage: Problem-Solution Fit (interview-grounded digital twins).

5. **Twin-2K-500 Digital Twin Dataset and Benchmark** (Toubia et al., Columbia Business School, Marketing Science, Aug 2025)
   - Paper: https://arxiv.org/abs/2505.17479
   - Journal: https://pubsonline.informs.org/doi/10.1287/mksc.2025.0262
   - GitHub: https://github.com/tianyipeng-lab/Digital-Twin-Simulation
   - Dataset: https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500/
   - Scope: 2,058 U.S. participants x 500 questions across 4 waves, including a 40-product pricing study and Wave-4 test-retest baseline.
   - Best fit stage: Business Model Fit (Pricing) and behavioral economics benchmarking.

6. **Using LLMs for Market Research (Conjoint and WTP)** (Brand, Israeli, and Ngwe, Harvard Business School and Microsoft, Nov 2025)
   - Paper: https://www.hbs.edu/ris/Publication%20Files/23-062_1f58623a-ee21-44b9-a262-276047bc5543.pdf
   - Summary: https://msi.org/working-paper/using-llms-for-market-research-2/
   - Validated accuracy: 50-90% of human WTP zero-shot on familiar product attributes (risk of up to 3x overestimate or sign flips on novel attributes without fine-tuning on prior human conjoint data).
   - Best fit stage: Business Model Fit (feature vs. price trade-off conjoint).

7. **Expected Parrot EDSL** (Open-Source Survey and Experiment Engine)
   - GitHub: https://github.com/expectedparrot/edsl
   - Role: MIT-licensed Python library to code discrete-choice conjoint surveys, randomize option order, run 100-300 isolated API calls across LLMs, and send the identical survey to real humans for side-by-side calibration.

8. **Microsoft TinyTroupe** (Open-Source Multi-Agent Persona Simulation)
   - GitHub: https://github.com/microsoft/tinytroupe
   - Role: Multi-agent focus groups (`TinyPerson` inside `TinyWorld`) for Problem-Solution Fit discovery, ad/landing-page critique, and objection brainstorming.

9. **Multi-Turn Closing** (EMNLP 2026 Main Paper)
   - GitHub: https://github.com/Bairong-Xdynamics/Benchmarking-LLM-Realistic-Selling-Skill
   - Validated accuracy: Multi-turn sales dialogue simulation with LLM process judge (r = 0.98 with humans) and fine-tuned SaleIntent-BERT buying-intent classifier (92.94% EN, 93.51% ZH).
   - Best fit stage: Funnel closing and WhatsApp/DM/email follow-up stress testing.

## Stage 0, Anti-Bias, Unit Economics, and Advanced Dynamics Benchmarks

10. **Retrieval-Augmented LLM Forecasting** (Halawi, Zhang, Yueh-Han, and Steinhardt, UC Berkeley, Feb 2024)
    - Paper: https://arxiv.org/abs/2402.18563
    - Validated accuracy: Retrieval-augmented LLM forecasting with automated news/information search achieved 71.5% accuracy (Brier score 0.179) on post-cutoff events vs. competitive human crowd aggregate 77.0% (Brier score 0.149), surpassing human crowds in several settings.
    - Best fit stage: Stage 0 Live Market Nowcast and Forecast Grounding.

11. **Wisdom of the Silicon Crowd** (Schoenegger, Tuminauskaite, Park, and Philip Tetlock, Science Advances, 2024)
    - Paper: https://arxiv.org/abs/2402.19379
    - PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC11800985/
    - Validated accuracy: Ensemble of 12 LLMs prompted with superforecasting principles (inside vs. outside view, clashing causal forces, probability ranges) matched a 925-human forecasting crowd. Identified LLM acquiescence bias (>50% drift) and showed accuracy improves when grounded in human expert/crowd medians.
    - Best fit stage: Stage 0 Macro-Forecast Synthesis and Anti-Hype Filtering.

12. **ForecastBench** (Dynamic Contamination-Free LLM Forecasting Benchmark)
    - Site: https://www.forecastbench.org/
    - Paper: https://arxiv.org/pdf/2409.19839
    - Finding: Single frontier LLMs without retrieval/scaffolding still trail human superforecasters on live unresolved questions, proving why Stage 0 must combine live web retrieval with credible institutional baselines.

13. **Dual-Response None (No-Choice) in Choice-Based Conjoint** (Brazell et al., 2006; Eggers et al., 2022; Marketing Letters, 2025)
    - Paper (2025): https://www.researchgate.net/publication/394386505_Dual_response_in_conjoint_analysis
    - Reference Chapter: https://research.rug.nl/files/198628555/Eggers2022_ReferenceWorkEntry_Choice_BasedConjointAnalysis.pdf
    - Validated property: Asking preferred option first, then enforcing a budget-constrained "would you actually buy or opt out" second step prevents equilibrium price overestimation and yields 30% more statistical information than collapsed no-choice models.
    - Best fit stage: Stage 3 Conjoint & Pricing Sweet Spot.

14. **Purchase Intent-to-Action Empirical Calibration** (Morwitz, Steckel, and Gupta, International Journal of Forecasting, 2007)
    - Paper: https://www.semanticscholar.org/paper/When-Do-Purchase-Intentions-Predict-Sales-Morwitz-Steckel/d9fd2c5fb6c107cc8979160be78c8b315818e3bb
    - Validated finding: Purchase intentions correlate significantly higher with real sales for existing products than for new (0-to-1) products, for durable vs. non-durable goods, and over short time horizons.
    - Best fit stage: Dual Mode (0-to-1 vs. Existing Business) discount factors.

15. **Monte Carlo Risk Analysis and Flaw of Averages** (Hertz, HBR 1964; Savage, HBR 2002)
    - Reference: https://www.researchgate.net/publication/294280492_Monte_Carlo_Simulation_in_Risk_Analysis_of_Investment_Projects
    - Validated property: Point-estimate financial models suffer from the Flaw of Averages when nonlinear variables (conversion, CAC, churn, margin) interact. Monte Carlo simulation generates P10/P50/P90 distributions and break-even probabilities, provided input distributions are anchored to Stage 0 base rates and Stage 2-3 empirical bounds.
    - Best fit stage: Stage 3.5 Unit Economics & Monte Carlo Stress-Test (`scripts/unit_economics_monte_carlo.py`).

16. **Buy 'Til You Die (BG/NBD) Retention & CLV** (Fader, Hardie, and Lee, Marketing Science, 2005; PyMC-Marketing)
    - GitHub: https://github.com/pymc-labs/pymc-marketing/blob/main/docs/source/notebooks/clv/bg_nbd.ipynb
    - Role: Industry-standard Bayesian CLV and churn modeling for existing businesses with transaction history (Recency, Frequency, Monetary).
    - Best fit stage: Post-Purchase Retention & Existing Business Audit.

17. **Multi-Agent Economic & Market Simulators** (EconAgent, AgentSociety 2, MALLES)
    - EconAgent (Li et al., 2024): https://arxiv.org/html/2310.10436v3
    - AgentSociety 2 (Tsinghua FIB Lab, Apache-2.0): https://github.com/tsinghua-fib-lab/agentsociety (arXiv:2607.11895)
    - MALLES Retail/Wholesale Sandbox (2026): https://arxiv.org/html/2603.17694v1
    - Role: Reference architectures for second-order market dynamics, competitor counter-moves, and multi-stakeholder B2B negotiation.

18. **Reference Class Forecasting & Pre-Mortem** (Flyvbjerg 2006/2008; Mitchell, Russo, and Pennington 1989)
    - Comparative Review: https://www.missionintelsystems.com/insights/premortem-and-reference-class
    - Epistemic note: Pre-mortem reduces overconfidence and surfaces local failure modes in lab studies, but does not quantify risk magnitude; pair it with Reference Class Forecasting (Stage 0 outside-view base rates) for defensible risk sizing.

19. **Curated Research Index**
    - GitHub: https://github.com/Persdre/awesome-llm-human-simulation (ICLR 2025, actively maintained).
