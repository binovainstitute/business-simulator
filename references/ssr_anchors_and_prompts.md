# SSR Anchor Sets and Stage Prompt Templates

## 1. Exact 6 Reference Statement Sets for Semantic Similarity Rating (SSR)

Use all 6 sets and average the resulting per-response PMFs (temperature T = 1.0, epsilon = 0.0) to reduce sensitivity to single-anchor phrasing:

- **Set 1 (Canonical Likelihood):**
  1. "It is very unlikely that I would buy this product."
  2. "It is rather unlikely that I would buy this product."
  3. "I am not sure whether I would buy this product or not."
  4. "It is rather likely that I would buy this product."
  5. "It is very likely that I would buy this product."

- **Set 2 (Payment Intent):**
  1. "I would definitely not pay for this service."
  2. "I probably would not pay for this service."
  3. "I might or might not pay for this service."
  4. "I would probably pay for this service."
  5. "I would definitely pay for this service."

- **Set 3 (Conversational Subscription):**
  1. "No, I have no interest in purchasing this and would skip it."
  2. "I doubt I would buy this; I am mostly skeptical."
  3. "I am on the fence and might try it, but I am undecided about paying."
  4. "This sounds useful and I would likely subscribe to it."
  5. "This is an easy yes and I will definitely subscribe."

- **Set 4 (Probability Gradient):**
  1. "Purchase is completely improbable; I do not want this."
  2. "Purchase is unlikely because I do not see enough value."
  3. "I am indifferent or uncertain about whether to purchase."
  4. "Purchase is probable if it works as described."
  5. "Purchase is highly probable; I really want to buy it."

- **Set 5 (Trial-to-Paid Conversion):**
  1. "I would pass on this and never subscribe."
  2. "I am unlikely to convert to a paid plan."
  3. "Maybe I would try it, depends on how it performs."
  4. "I would happily pay for this after trying it."
  5. "I am very likely to sign up and pay immediately."

- **Set 6 (Compact Likert):**
  1. "Strongly unlikely to purchase."
  2. "Unlikely to purchase."
  3. "Neither likely nor unlikely to purchase."
  4. "Likely to purchase."
  5. "Strongly likely to purchase."

## 2. Stage 1 Prompt Template (Multi-Agent Focus Group)

Simulate 5 contrasting personas discussing the problem space BEFORE seeing pricing:
- Persona A: High-intent early adopter already using a workaround.
- Persona B: High-income, time-poor buyer who pays for convenience.
- Persona C: Budget-tight user who avoids recurring subscriptions.
- Persona D: Incumbent-happy skeptic (satisfied with existing free app/tool).
- Persona E: Friction/privacy-sensitive buyer who drops off during technical setup.

Ask each persona:
1. "How do you solve this problem today, and what annoys you most about it?"
2. "If a new tool promised [core value prop] via [onboarding step], where would you hesitate or quit?"

## 3. Stage 2 Prompt Template (Free-Text Likert Rating (FLR) + SSR Words-First)

For each of the 25 personas independently:
- Condition on: Name, Age, Annual/Monthly Income (local currency), City, Current Incumbent Tool, and 1-sentence Spending Habit.
- Show the exact product description, funnel steps, and price without hype ("write it like the label on the box").
- Instruction: "Answer in your own words in 1-2 sentences: How likely are you to buy this product? Do not give a score, no pros/cons list, no advice. If you would walk past it, say so."
- Follow-up Rating Expert Step (FLR): Look only at the 25 text answers and assign 1-5 (`5 = very likely`, `4 = likely`, `3 = might or might not`, `2 = unlikely`, `1 = very unlikely`). Do not be kind and do not aim for the middle.
- SSR Step: Pass all 25 text responses (and optional 1-sentence intent distillations if offline) into `scripts/ssr_and_sweetspot_engine.py`.

## 4. Stage 3 Prompt Template (Dual-Response Controlled Variant Test)

Keep the exact same 25 personas and fixed technical constraints. Present 4 variants (A: Baseline, B: Friction Fix @ same price, C: Value-Anchored Mid Price, D: Premium Concierge Tier).
For each persona and variant, capture:
- Updated free-text reaction (1 sentence)
- FLR score (1-5)
- SSR PMF and P(4-5)
- Expected Period Revenue per 100 Leads = `Buy % x Period Price`

## 5. Stage 4 Prompt Template (Multi-Turn Closing Stress-Test)

Pick 2 personas who scored 2 or 3 on the winning variant. Instruct them:
"Stay strictly in character as [Name]. Do not help the founder sell and do not change your mind just to be polite. Respond realistically to each follow-up message across 3 turns until you either commit to the trial/purchase or explain the exact dealbreaker."
