# Work - Aswath Damodaran
Rebuilt 2026-11-14; source cutoff 2026-11-09

## 1. The analytical architecture

Damodaran’s toolkit connects a business story to cash flows, risk and the price paid. The model changes with the business; the economic principles remain consistent.

The working sequence is:

1. Identify the instrument, ownership claim and decision.
2. Describe the business, its operating geography and economic life cycle.
3. Translate the story into revenues, margins, taxes, reinvestment and financing.
4. Estimate current, comparable-risk opportunity costs.
5. Model maturation, competitive erosion, survival and recovery.
6. Bridge operating value to the common shareholder’s claim.
7. Compare independently estimated value with price.
8. Reverse-engineer price into required operating outcomes.
9. Choose an action consistent with uncertainty, portfolio exposure and the feasible holding period.
10. Update when evidence changes the story.

Keep these judgments separate:

| Judgment | Question |
|---|---|
| Business quality | Can the business earn attractive returns? |
| Management quality | What does management add relative to continuing the existing strategy? |
| Value creation | Do investment returns exceed capital costs? |
| Intrinsic value | What are the expected owner cash flows worth? |
| Pricing | What will others pay under comparable prices, supply, demand and sentiment? |
| Investment attractiveness | Does the current price adequately compensate this investor? |
| Convergence | Why, when and within whose holding period might price approach value? |

A transformative technology can produce poor investments. A declining business can be attractive at the right price. A correct valuation can coexist with years of adverse pricing.

---

## 2. The core formula sheet

### 2.1 Intrinsic value and claim matching

For a cash-generating asset:

\[
V_0=\sum_{t=1}^{N}\frac{E(CF_t)}{(1+k)^t}
\]

With changing annual discount rates:

\[
V_0=\sum_{t=1}^{N}
\frac{E(CF_t)}
{\prod_{j=1}^{t}(1+k_j)}
\]

Match the cash flow and discount rate:

| Cash flow | Discount rate | Result |
|---|---|---|
| FCFF: cash flow before debt payments | Weighted average cost of capital | Operating value |
| FCFE: cash flow after debt payments | Cost of equity | Equity value |
| Sustainable dividends | Cost of equity | Dividend-based equity value |
| Certainty-equivalent cash flows | Default-free rate | Risk-adjusted present value |

Probability-weighted cash flows remain expected cash flows. Probability weighting does not itself convert them into certainty equivalents.

Equivalent DCF, excess-return and certainty-equivalent models should produce identical values when assumptions, timing and claim boundaries are consistent. Model complexity needs an economic purpose.

### 2.2 Operating and equity cash flows

\[
FCFF=EBIT(1-T)-Reinvestment
\]

\[
Reinvestment=(Capital\ expenditures-Depreciation)
+\Delta Noncash\ working\ capital
\]

Acquisitions and economically long-lived intangible spending belong in reinvestment when they perform that function.

\[
FCFE=Net\ income+Noncash\ charges-Capital\ expenditures
-\Delta Noncash\ working\ capital+Net\ borrowing
\]

\[
Net\ borrowing=New\ borrowing-Debt\ repayments
\]

FCFE measures potential shareholder distributions. Dividends plus buybacks measure actual aggregate distributions.

Negative FCFE requires existing reserves or fresh equity. Positive FCFE permits a payout but does not automatically require one.

### 2.3 Growth, capital productivity and value creation

\[
g_{operating}=Reinvestment\ rate\times ROC
\]

\[
g_{equity}=Retention\ rate\times ROE
\]

\[
Stable\ operating\ reinvestment=\frac{g}{ROC}
\]

\[
Stable\ equity\ reinvestment=\frac{g}{ROE}
\]

\[
Sustainable\ equity\ payout=1-\frac{g}{ROE}
\]

For revenue-driven forecasts:

\[
Reinvestment_t=
\frac{\Delta Revenue_t}{Incremental\ sales\text{-}to\text{-}capital}
\]

Move investment earlier when capacity must precede revenue.

The value-creation tests are:

\[
ROC>WACC
\]

\[
ROE>k_e
\]

Growth magnifies the consequences of these spreads. It expands value when returns exceed the hurdle and destroys value when they fall short.

**Dated calibrations**

- **2024-03-22:** 30% ROC × 80% reinvestment = 24% operating growth.
- **2025-12-03:** 3% growth at 15% ROE requires 20% reinvestment and permits 80% payout.
- **2013-03-28:** 26.51% equity reinvestment × 16.71% ROE supports approximately 4.43% earnings growth.
- **2013-09-24:** A business earning 5% against a 10% capital cost fell from $1 billion no-growth value to $792.47 million when growth increased to 5%.

Improved efficiency on existing assets can temporarily raise earnings without equivalent new investment. Do not extrapolate that source indefinitely.

### 2.4 Terminal value

\[
TV_N=\frac{FCFF_{N+1}}{WACC_{stable}-g}
\]

Rebuild terminal cash flow:

\[
FCFF_{N+1}
=EBIT_{N+1}(1-T)
\left(1-\frac{g}{ROC_{stable}}\right)
\]

For equity:

\[
TV_N=
\frac{NI_{N+1}\left(1-\frac{g}{ROE_{stable}}\right)}
{k_{e,stable}-g}
\]

Terminal assumptions must move together:

- Growth falls to a sustainable economic rate.
- Reinvestment supports that growth.
- Risk and financing reflect maturity.
- Taxes reflect sustainable operating circumstances.
- Excess returns fade unless defensible barriers support persistence.
- Declining businesses can contract, expire or liquidate.

His later working ceiling is perpetual growth at or below the valuation currency’s risk-free rate. In the **2025-12-03** calculations, roughly 4% served as the stable-growth ceiling.

A large terminal-value share is normal for long-lived equities. It can exceed 100% when early cash flows are negative. The relevant question is whether the operating path and terminal economics are credible.

A terminal EBITDA multiple converts the exercise into forward pricing.

### 2.5 Excess-return valuation

For equity:

\[
Equity\ value
=Book\ equity_0+
PV\left[(ROE_t-k_{e,t})Book\ equity_{t-1}\right]
\]

For operating assets:

\[
Operating\ value
=Invested\ capital_0+
PV\left[(ROC_t-WACC_t)Invested\ capital_{t-1}\right]
\]

These forms expose what growth contributes beyond the capital invested.

### 2.6 Cost of equity and capital

\[
k_e=R_f+\beta ERP_{mature}+\lambda CRP
\]

Here:

- \(\beta\) measures business exposure to mature-market equity risk.
- \(CRP\) is incremental country compensation.
- \(\lambda\) measures company-specific country exposure, centered on one.

\[
WACC=
k_e\frac{E}{D+E}
+k_d(1-T_m)\frac{D}{D+E}
\]

Use market-value financing weights, current borrowing opportunity costs and usable marginal tax benefits.

A standard leverage adjustment is:

\[
\beta_L=\beta_U
\left[1+(1-T_m)\frac{D}{E}\right]
\]

Prefer bottom-up business betas to noisy individual-stock regressions. Unlever comparable firms, adjust for cash, weight the current business mix and relever for the company’s financing.

A discount rate inferred from the company’s own price cannot independently validate that price.

### 2.7 Survival and distress

When the operating valuation is conditional on survival:

\[
V=p_{survival}V_{going\ concern}
+(1-p_{survival})V_{failure}
\]

With annual conditional failure probabilities \(q_t\):

\[
p_{survival,t}=\prod_{j=1}^{t}(1-q_j)
\]

Specify what happens after failure, including recoveries and competing claims. Apply limited liability to common equity.

Do not both reduce expected cash flows for failure and add another full failure penalty through the discount rate.

### 2.8 Operating value to common equity

\[
\begin{aligned}
Common\ equity={}&Operating\ value\\
&+Cash+Nonoperating\ assets+Retained\ issuance\ proceeds\\
&-Debt-Debt\text{-}like\ obligations\\
&-Outside\ ownership\ claims-Outstanding\ employee\ options\\
&-Other\ senior\ or\ differentiated\ claims
\end{aligned}
\]

\[
Value\ per\ share=
\frac{Common\ equity}{Actual\ current\ common\ shares}
\]

Include restricted stock in the appropriate share count. Trace IPO proceeds to their recipient. Proceeds withdrawn by selling owners do not become company cash.

### 2.9 Currency conversion

\[
k_{local}=
(1+k_{base})
\frac{1+\pi_{local}}{1+\pi_{base}}-1
\]

For an exchange rate expressed as local currency per base-currency unit:

\[
S_t=S_0
\left(\frac{1+\pi_{local}}{1+\pi_{base}}\right)^t
\]

Use the same inflation assumptions in revenues, costs, growth, discount rates and exchange rates. Changing currencies changes measurement units, not the underlying business value.

### 2.10 Control, synergy and advantages

\[
Control\ value=V_{optimal}-V_{status\ quo}
\]

\[
Expected\ control\ value
=p_{change}(V_{optimal}-V_{status\ quo})
\]

\[
Synergy=
V_{combined,\ with\ synergy}
-V_{target,\ including\ control}
-V_{bidder}
\]

For a brand:

\[
Brand\ value=
\left[
(V/S)_{branded}-(V/S)_{generic}
\right]Sales
\]

For a key person:

\[
Key\text{-}person\ value=
V_{with\ person}-V_{without\ person}
\]

Include succession, team development, avoided mistakes and costs. A contribution can become negative.

---

## 3. Multiples: derive the economics before choosing a band

### 3.1 Fundamental multiple relationships

For a stable equity business:

\[
Forward\ P/E=
\frac{1-g/ROE}{k_e-g}
\]

\[
P/B=\frac{ROE-g}{k_e-g}
\]

For operating assets:

\[
EV/Invested\ capital=
\frac{ROC-g}{WACC-g}
\]

For stable operating revenue:

\[
EV/Sales=
\frac{After\text{-}tax\ operating\ margin
\left(1-g/ROC\right)}
{WACC-g}
\]

For equity revenue:

\[
P/Sales=
\frac{Net\ margin\left(1-g/ROE\right)}
{k_e-g}
\]

These relationships explain why the same multiple can mean different things across firms.

- Higher growth requires reinvestment.
- High growth with poor returns can lower value.
- High margins need capital-productivity analysis.
- Low P/B can be justified by below-cost ROE.
- Cash can inflate reported P/E.
- EBITDA leaves out taxes, capital expenditure and debt service.

### 3.2 His numerical anchors and screens

| Date | Number or band | Working interpretation |
|---|---|---|
| 2012-06-12 | No growth, full payout, 8% equity cost → P/E 12.5× | A fundamental anchor, not a universal fair multiple |
| 2009–2012 rules | EV/EBITDA below 6×; single-digit P/E; PEG below 1 | Reassess fundamentals before calling them cheap |
| 2012-06-12 | P/E <10.11×; EPS growth >13.50%; book D/E <27.21%; ROE >13.60% | Combined screen produced 19 candidates |
| 2012-06-12 | EV/EBITDA <4.51×; revenue growth >7%; D/E <27.21%; ROIC >9.41% | Combined operating screen produced 13 candidates |
| 2012-06-25 | EBITDA multiple <8×; ROC <7.5%; book debt/capital <10%; cash/value >10%; insiders <10% | Preliminary activist-target screen |
| 2025-01-01 teaching case | Bank P/B <2.07×; ROE >11.82%; volatility <21.93% | Combined bank screen, not a P/B rule alone |
| 2025-04-20 discussion of April 18 screen | Capitalization >$100m; decline >20% since March 28; P/E <15×; yield >1%; net debt/EBITDA <2× | Eight contrarian candidates |
| 2026-11-03 | 5% growth, 20% ROE, 15% equity cost → forward P/E about 7.5× | High required returns imply much lower justified pricing |
| 2026-11-03 | 12% capital cost → about 9× operating income or 6–7× EBITDA in his illustration | Check whether an asserted hurdle fits observed pricing |

The **2025-01-01** EV/EBITDA teaching illustration produced **8.24×**, using 36% tax, capex/EBITDA of 30%, depreciation/EBITDA of 20%, 10% WACC, no working-capital requirement and 5% perpetual growth.

There is no universal P/E ceiling of 50×, 80× or 100×, and no universal revenue-multiple ceiling of 2×.

### 3.3 The multiple-comparison checklist

Before using a multiple:

- [ ] Match equity value with an equity denominator.
- [ ] Match enterprise value with an operating denominator.
- [ ] Align trailing, current and forward periods.
- [ ] Standardize gross versus net revenue.
- [ ] Correct material lease, R&D and compensation differences.
- [ ] Inspect cash, gross debt, losses and excluded firms.
- [ ] Control for growth, margins, returns, reinvestment, risk and payout.
- [ ] Check survival, voting rights, liquidity and control differences.
- [ ] Use current pricing distributions.
- [ ] Discount future pricing estimates and include intermediate cash flows.

For industry P/E, aggregate capitalization and aggregate net income. Do not treat the average of individual P/Es as the same object.

### 3.4 PEG and forward pricing

\[
PEG=\frac{P/E}{Expected\ earnings\ growth}
\]

Use consistent EPS definitions, forecast horizons and growth sources. He generally avoids forward P/E in PEG because growth can enter twice.

PEG below one does not establish undervaluation. PEGY partly recognizes dividends but omits buybacks.

For exit-multiple analysis:

\[
V_0=
PV(Intermediate\ cash\ flows)
+PV(Expected\ exit\ price)
\]

The exit price still embeds cash flows beyond the sale date. A three- or five-year exit does not remove the need to understand long-term economics.

---

## 4. Reconstruct the economic accounts

### 4.1 Leases

Capitalize existing contractual lease commitments at the current pretax borrowing cost:

\[
Lease\ debt=
PV(Unpaid\ contractual\ lease\ commitments)
\]

Exclude leases that have not yet been undertaken. Carry the adjustment through operating income, depreciation, capital, taxes, debt, reinvestment and discount rates.

**2009-04-01 examples**

| Company | Unadjusted value/share | Lease-adjusted value/share |
|---|---:|---:|
| Target | $26.33 | $26.50 |
| Abercrombie & Fitch | $59.14 | $27.12 |
| Starbucks | $6.49 | $3.73 |

These changes came from correcting contaminated profitability and reinvestment inputs. Consistent reclassification alone should leave correctly calculated direct equity value approximately unchanged, absent tax effects.

### 4.2 R&D, content and customer acquisition

Capitalize spending according to economic purpose and useful life:

\[
Adjusted\ operating\ income
=Reported\ operating\ income
+Current\ investment\ expense
-Amortization\ of\ synthetic\ asset
\]

Add the unamortized asset to invested capital and adjust reinvestment consistently.

Useful lives depend on the business:

- **Amgen, 2009-09-01:** ten-year research life.
- **Amazon, 2024-02-15:** three-year R&D capitalization.
- **Alphabet, 2024-03-22:** three-year R&D capitalization.
- Customer-acquisition capitalization requires durable relationships and evidence supporting their useful life.
- Content capitalization must reflect the period over which content supports revenue and retention.

**Amgen, 2009-09-01**

\[
Adjusted\ EBIT
=5.594+3.030-1.694
\approx \$6.930bn
\]

The research asset was $13.284 billion. Value was $62.97 per share with capitalization, versus $43.63 conventionally and a $47.47 market price.

### 4.3 Stock compensation

Treat future stock grants as compensation expense. Treat already-issued options as separate outstanding claims.

These are different burdens:

| Item | Treatment |
|---|---|
| Future grants | Reduce future earnings and cash flows |
| Outstanding options | Deduct option value from aggregate equity |
| Restricted stock | Include in current ownership claims |
| Investment-related stock compensation | Capitalize only with the related investment and amortize consistently |

Do not replace explicit option valuation with a diluted-share denominator and then deduct the options again.

His option-adjusted pricing measure:

\[
Option\text{-}adjusted\ P/E=
\frac{Market\ capitalization+Outstanding\ option\ value}
{GAAP\ net\ income}
\]

### 4.4 Balance sheets and corporate groups

Cross-check closing balances against annual flows and intervening transactions.

For a parent-only valuation:

\[
Equity=Parent\ operating\ value-Parent\ net\ debt+Holdings
\]

For a consolidated valuation, subtract consolidated net debt and the fair value of outside subsidiary ownership.

Choose separate-component valuation when subsidiaries have different economics. Eliminate internal transactions and recognize corporate costs.

---

## 5. Discount rates, equity premiums and country risk

### 5.1 Capital costs are opportunity costs

A desired return is not a cost of capital. Neither a private-owner target nor a VC negotiating return becomes economically justified merely because it is customary.

His distribution checks include:

| Measurement date | US median WACC | Global median WACC |
|---|---:|---:|
| Beginning 2022, reported 2024-01-28 | 5.8% | 6.3% |
| Beginning 2023, reported 2024-01-28 | 9.6% | 10.6% |
| Beginning 2024 | 7.9% | 8.7% |
| January 2025 | 8.35% | 9.06% |
| February 2026 report | 7.79% | — |

**2026-02-05 central 80% ranges**

- US WACC: **5.26–9.88%**.
- Global WACC: **6.28–11.66%**.
- Illustrative global AI maturation: **11.66% → 8.65%**.
- Illustrative US startup maturation: **9.88% → 7.79%**.

**2026-11-03 technology ranges**

- Cost of equity, central 80%: **9.88–14.49%**.
- Cost of capital, central 80%: **9.02–12.27%**.

Use these distributions to identify implausible inputs. Do not spend most of the analysis refining a rate while leaving consequential operating assumptions weak. His **2018-01-26** guidance treated more than 20–25% of valuation time on capital costs as excessive even for mature firms.

### 5.2 Infer the equity premium from prices

Solve the required return that equates the index price to expected shareholder cash flows:

\[
Index_0=
\sum_{t=1}^{N}\frac{Expected\ distributions_t}{(1+k_e)^t}
+\frac{Terminal\ value_N}{(1+k_e)^N}
\]

Then:

\[
Implied\ ERP=k_e-R_f
\]

Include buybacks. Normalize temporary releases of accumulated cash when economics require it. Use aggregate earnings growth to avoid counting buyback-driven EPS growth twice.

At a fixed price:

- Lower expected cash flows produce a lower inferred return.
- Higher growth produces a higher inferred return.

That inference is different from increasing the required discount rate in a fair-value model, which lowers value.

### 5.3 Dated premium anchors

| Reference point | Expected equity return | Rate benchmark | Implied premium |
|---|---:|---:|---:|
| Beginning 2009 | 8.64% | 2.21% | 6.43% |
| Beginning 2010 | 8.20% | 3.84% | 4.36% |
| Beginning 2013 | 7.54% | 1.76% | 5.78% |
| Beginning 2018 | 7.49% | 2.41% | 5.08% |
| Beginning 2023 | 9.82% | 3.88% | 5.94% |
| Beginning 2024 | 8.48% | 3.88% | 4.60% |
| Beginning 2025 | 8.91% | 4.58% | 4.33% |
| Beginning October 2026 | 8.99% | 5.29% Treasury | 3.70% |

The October 2026 return was also **3.92% above the 5.07% default-free rate**. Treasury-relative and default-free-relative premiums answer different benchmark questions.

His applied company-valuation inputs were not always identical to a particular implied observation: **5.80% for 2013** versus directly implied **5.78%**, for example.

### 5.4 Payout normalization materially changes ERP

| Beginning-of-year estimate | Raw-payout ERP | Sustainable-payout ERP |
|---|---:|---:|
| 2016 | 6.12% | 5.16% |
| 2017 | 5.69% | 4.50% |

The early-2017 adjustment reduced payout from approximately 106.54% toward 82.30%.

Early-2018 payouts were below earnings and near their ten-year average, so he made no separate correction.

By **2026-03-11**, alternative beginning-2026 constructions included:

- Baseline ERP: **4.23%**.
- Payout-convergence ERP: **4.18%**.
- Normalized earnings and payout: **3.62%**.
- Net-buyback construction: **3.96%**.

Forecast earnings were the largest error source.

### 5.5 Choose the estimator for the decision

| Estimator | Principal use |
|---|---|
| Current implied ERP | Market-neutral company valuation and prospective compensation |
| Long-period average implied ERP | Explicit market-normalization views and some long-lived investment decisions |
| Historical realized ERP | Historical evidence subject to sampling and structural tests |
| Survey ERP | Evidence about expectations and sentiment |

Using 6% when the market implies 4% embeds approximately 25–30% lower aggregate value in his illustrations. Even a 5% input against a 4% market premium disproportionately depresses growth-company values.

He calculates implied premiums monthly and monitors more frequently during unsettled conditions.

### 5.6 Historical-premium audit

Check:

- Calendar length and standard error.
- Bills versus long-term bonds.
- Arithmetic versus geometric averaging.
- Survivorship and failed markets.
- Serial dependence and structural change.
- Index coverage and weighting.
- Tax and inflation conventions.

More frequent observations do not manufacture independent history.

**2026-07-13:** The January-2026 US geometric stock-over-Treasury premium for 1928–2025 was **5.48%**; the separately reported 21-market historical alternative was **3.20%**.

Long US histories still left standard errors above two percentage points. Historical specifications and averaging choices are economically consequential.

### 5.7 Size is not a fundamental risk source

Measure distress, failure and illiquidity directly.

His evidence against a mechanical size surcharge includes:

- Removing January essentially eliminates the historical effect.
- Results concentrate in the smallest firms.
- Equal weighting strengthens the reported premium.
- **1981–2025 small-cap premium: −0.83%**, reported **2026-03-11**.
- January-2026 implied small-cap/S&P premiums: **4.38%/4.23%**, a **0.15-point** difference.

Winner-take-all economics can weaken the structural basis for assuming a twentieth-century small-cap payoff will return.

### 5.8 Country-premium construction

A practical construction:

\[
CRP=Default\ spread
\times
\frac{\sigma_{equity}}{\sigma_{government\ bond}}
\]

\[
Country\ ERP=ERP_{mature}+CRP
\]

Use pooled volatility when local bond trading makes country-specific ratios unstable.

**Corrected July 2026 implementation, stated 2026-07-15**

- Mature-market ERP: **4.20%**.
- Pooled five-year emerging-market equity/bond volatility ratio: **1.55**.
- A 2% default spread therefore becomes a **3.10% country premium**.
- Use the corrected, generally lower July estimates through January 2027.

Triangulate:

- Ratings.
- Same-currency, same-maturity sovereign bonds.
- Adjusted CDS.
- Comparable political-risk or PRS scores.

Ratings offer coverage but lag. CDS reacts faster but contains liquidity, demand, counterparty and contractual effects. Scores establish rankings, not proportional risk: PRS 80 is not twice as safe as 40.

### 5.9 Assign exposure through operations

\[
\lambda=
\frac{Company\ domestic\ revenue\ share}
{Market\text{-}average\ domestic\ revenue\ share}
\]

The **2018 illustration restated 2026-07-13** used:

- Embraer: 6% Brazilian revenue.
- Embratel: 100%.
- Market average: 75%.

Thus:

\[
\lambda_{Embraer}=0.08
\]

\[
\lambda_{Embratel}\approx1.333
\]

Use:

- Revenue geography for consumer and service businesses.
- Reserves or production for resources.
- Sales and production for manufacturers.
- Project-specific geography for individual investments.

Beta cannot carry all country risk. Separate discrete losses from residual nondiversifiable compensation.

### 5.10 Default-free rates and currency consistency

\[
R_f=Government\ yield-Sovereign\ default\ spread
\]

Local-currency borrowing is not automatically default-free.

**2025-07-31**

\[
4.24\%-0.27\%=3.97\%
\]

That default-free dollar rate accompanied a separation of US-specific country risk from the Aaa mature-market baseline.

**2026-07-13 Brazil conversion**

- Dollar equity cost: **11.31%**.
- Brazil/US expected inflation: **9%/2.5%**.
- Full inflation conversion: **18.37%**.
- Replacing only the risk-free rate produced **19.62%**.

The full conversion preserves consistent economics.

---

## 6. Sector and business-model modules

### 6.1 Young growth companies and IPOs

Build from attainable market share or physical capacity. Forecast:

- Market size and adoption.
- Share and revenue capture.
- Margins and operating leverage.
- Reinvestment and investment lead times.
- Loss carryforwards.
- Financing deficits.
- Survival and recovery.
- Mature economics.

A DCF produces pre-money value. Add only fresh financing retained by the business, and separately recognize any improvement in survival.

VC target returns can bundle survival, dilution, negotiation and exit pricing. Targets of 30%, 50% or 70% are not independent measurements of comparable-risk capital costs.

For IPOs, separate:

1. Offer-price access and allocation.
2. Opening-market purchase price.
3. Financing retained by the company.
4. Selling-owner proceeds.
5. Restrictions and lockups.
6. Long-term value.

### 6.2 Banks and financial services

Value equity directly. Debt is operating raw material.

Use:

- Normalized net income.
- Sustainable ROE.
- Regulatory capital.
- Growth in risk-weighted assets.
- Retention and potential distributions.
- Cost of equity.
- Competitive erosion.

\[
Potential\ payout=1-\frac{g}{ROE}
\]

P/B requires joint interpretation with ROE, growth, capital adequacy, risk and asset quality.

**Citi teaching cases**

- **2023-05-07:** approximately **$69 potential-equity-cash-flow value** versus **$46.32** on May 5.
- **2024-03-22:** approximately **$56 dividend value** in a separate dividend construction.
- P/B comparison: Citi **0.5×**, JPMorgan **1.5×**, large-bank median **1.04×**.
- The potential-cash-flow case used terminal ROE **9.50%** against equity cost **11.67%**.

Value below book can coexist with value above market price.

### 6.3 Subscriptions, users and platforms

\[
Operating\ value=
Value\ of\ existing\ users
+Value\ of\ future\ users
-PV(Shared\ costs)
\]

Existing-user value depends on retention-weighted after-tax contribution:

\[
V_{user}=
\sum_t
\frac{
p_{retained,t}
(Revenue_t-Servicing\ cost_t)(1-T)
}{(1+k)^t}
\]

Future-user value subtracts acquisition costs.

Check:

- Retention and economic life.
- Revenue growth per user.
- Servicing-cost growth.
- Acquisition cost.
- Fixed versus variable costs.
- Shared content and technology spending.
- Data differentiation.
- Counterparty incentives.
- Network effects and switching costs.

Acquisition losses can be compatible with value. Servicing losses become worse as usage grows.

**2018 cohort calibrations**

| Model | Existing-user value | Net new-user value |
|---|---:|---:|
| Netflix | $508.89 | $397.88 |
| Spotify | $108.65 | $81.35 |

Netflix’s **2018-04-16** assumptions included a 15-year life, 92.5% renewal, 5% user-revenue growth, 2% servicing-cost growth, 25% tax and 7.95% capital cost.

Despite valuable users, shared content, technology, debt and options reduced Netflix to **$172.82 per share versus $275**.

MoviePass illustrated the opposite economics: a daily movie for $10 monthly while paying theater ticket costs. More usage deepened losses; potential data did not establish an exclusive monetization advantage.

### 6.4 Advertising

Build revenue from the finite advertising market and expected share. Sum company ambitions before accepting each independently.

His capacity tests included:

- **2013-10-14:** projected online market **$303.04 billion** versus **$319.2 billion** aggregate company-implied revenue.
- **2015-08-28:** implied 2025 revenue **$523 billion** versus an optimistic **$466 billion** market.
- **2018-04-19:** Google and Facebook captured almost **84% of 2017 digital-advertising growth**.

The market can expand and individual winners can outperform. Collective expectations still require reconciliation.

### 6.5 Automobiles, EVs and related businesses

Translate revenues into vehicle prices, annual units and weekly production.

Keep consistent:

- Mass-market scale and pricing.
- Competitive share.
- Manufacturing margins.
- Capacity investment.
- Durable output.
- Financing requirements.
- Shared demand across vehicles, FSD and robotaxis.

Do not independently maximize all related businesses. Robotaxi success can reduce vehicle ownership and FSD-package demand.

**Tesla, 2018-06-28**

- Base value: approximately **$186** versus **$340**.
- Eight negative-cash-flow years.
- Fresh capital: **$22 billion**.
- Industry median pretax margin: **4.81%**.
- No top-ten automaker above **10%**.

An exceptional **$412** scenario required more than **$120 billion revenue**, **12% margin**, sales-to-capital around **2.25** and **8.29% capital cost**. It still required **$14 billion** fresh capital.

### 6.6 Commodities, cyclicals and finite resources

Normalize on current scale or an explicit commodity price. Adjust connected inputs together:

- Revenue and margins.
- Reinvestment.
- Taxes.
- Financing.
- Recovery timing.
- Country risk.

Compare immediate normalization with delayed recovery. Stress further deterioration rather than assuming a cycle guarantees recovery.

Finite reserves may require a finite-life valuation. Keep developed-reserve DCF separate from undeveloped-reserve options.

**Toyota, 2009 case**

- Normal margin: **7.33%**.
- Growth: **1.50%**.
- Capital cost: **5.09%**.
- Immediate-normalization value: **¥4,735**.
- Three-year-normalization value: **¥3,943**.
- February 2009 price: **¥3,060**.

**Petrobras, 2015-02-10**

At oil near **$51.69**, business value was **$62.4 billion** against **$135.1 billion debt**. Low P/E and P/B did not preserve common-equity value.

### 6.7 Decline and distress

Diagnose structural decline separately from financing distress.

Decline indicators:

- Persistent real revenue weakness.
- Recurring margin deterioration.
- Shrinking demand.
- Weak peers even during favorable conditions.
- Poor returns on incremental investment.

Distress indicators:

- Cash burn.
- Interest and principal burdens.
- Refinancing exposure.
- Restricted funding.
- Customer, employee and supplier reactions.

Compare continuation, contraction, repair, sale and liquidation. Allow disinvestment and capital release.

A weak existing business may be worth continuing without deserving another dollar of expansion capital.

### 6.8 Brands and luxury

Value changed behavior, particularly sustainable premium pricing for the same product. Separate brand from product quality, design, networks, legal protection and switching costs.

**Ferrari, 2015-10-15**

- Scarcity strategy equity: **€6.310 billion**, approximately **€31.5 per share**.
- Doubling unit sales over ten years: **€6.042 billion**.
- Rumored offering price: **€50**.

Expansion sacrificed margins and raised risk and selling costs. Greater volume did not create greater value.

**Coca-Cola, 2024-10-01**

- Branded enterprise value: **$281.15 billion**.
- Generic-margin case: **$50.9 billion**.
- Branded-peer margin case: **$149.75 billion**.

The counterfactual determines the measured brand contribution.

### 6.9 Acquisitions, control and restructuring

Decompose the purchase into:

- Standalone operations.
- Feasible control improvements.
- Buyer-specific synergy.
- Genuinely exclusive options.

Require benefits to exceed the premium and implementation costs. Use the target’s risk.

Prefer specific operating mechanisms over EPS accretion, organizational labels or purchased growth.

**SABMiller, 2015-10-23**

- Standalone equity: approximately **$51.5 billion**.
- Control improvement: **$4.7 billion**.
- Optimistically immediate synergy: **$14.6 billion**.

Even that construction did not justify ABInBev’s premium.

For separations, identify the actual constraint removed: operating interference, financing, regulation or capital allocation.

### 6.10 Real options

Add option value only when an opportunity is discretionary, economically material, protected and absent from the base DCF.

Map:

| Option input | Economic question |
|---|---|
| Underlying value | What would developed operations be worth? |
| Exercise cost | What investment is required? |
| Life | How long does exclusive access survive? |
| Uncertainty | What drives the opportunity’s payoff? |
| Delay cost | What is lost by waiting? |
| Competition | Can others preempt or replicate it? |
| Contract terms | Are there caps, guarantees or counterparty risks? |

**Avonex example, presented 2009-04-08**

- Remaining protection: **17 years**.
- Immediate NPV: **$547 million**.
- Black-Scholes value: **$907 million**.
- Time premium: **$360 million**.
- Binomial value: **$915 million**.

Positive development NPV did not automatically make immediate exercise optimal.

### 6.11 Trophy assets, gold and Bitcoin

Sports franchises combine financial cash flows, ownership utility and resale demand. Emotional utility can sustain prices above cash-flow value without a convergence catalyst.

Gold and Bitcoin do not provide standalone cash flows for DCF valuation. Analyze their pricing through demand, supply, monetary use, scarcity, trust, opportunity cost and sentiment.

For gold insurance, define the catastrophe and size the protection accordingly. On **2025-11-06**, he argued meaningful protection required closer to **15–20%**, rather than **3–5%**.

Bitcoin’s 21 million cap constrains supply; it does not establish durable demand.

---

## 7. The AI toolkit

### 7.1 Map the industry’s cash-flow chain

| Layer | Immediate economics | Main valuation question |
|---|---|---|
| Suppliers | Sell chips, power and construction inputs | Can growth and exceptional margins survive slower expansion? |
| Builders | Spend on infrastructure before collecting adequate cash flow | Will utilization and returns justify capacity? |
| Product companies | Incur development, compensation and compute costs | Will customers pay enough recurring revenue? |
| Users | Adopt tools or replace tasks and employees | Who retains productivity savings? |

Supplier revenue does not prove builder value creation. Product growth does not prove affordable end-user economics.

Industry progression:

**Hype → investment → business building → user monetization**

By **2026-11-09**, he placed AI in business building, with the user stage determining survival.

### 7.2 Bound demand by purchased benefits

His **2026-08-20** framework:

| Adoption outcome | Market boundary |
|---|---:|
| Auxiliary tools | Below $1 trillion |
| Selective replacement of expensive workers | $2–5 trillion |
| Broad skilled-worker replacement | $5–10 trillion |
| Above $10 trillion | Requires broad replacement of most workers |

On **2026-11-03**, he placed the potential **$5–10 trillion** market at the end of the next decade.

Build demand from:

- Replaceable tasks and wages.
- Geography and affordability.
- Actual customer spending.
- Adoption speed.
- Customer-retained savings.
- Institutional and regulatory constraints.

A $6,000-per-day agent cannot economically replace a $30,000-per-year worker.

### 7.3 Separate premium and mass-market AI

| Dimension | Mass-market AI | Premium AI |
|---|---|---|
| Pricing | Low prices | Customization and usage pricing |
| Model structure | Open models can compete strongly | Frontier capability must justify payment |
| Advantage | Scale and cost leadership | Customer integration and switching friction |
| Cost test | Low delivery cost at broad adoption | High contribution after compute and service costs |

When marginal compute costs matter, usage pricing is more sustainable than unlimited subscriptions.

Token-price declines do not guarantee lower total costs if consumption expands.

### 7.4 Trace commitments and contagion

For each contract, identify:

- Enforceability.
- Fixed versus flexible amounts.
- Payment timing.
- Capacity delivery.
- Counterparty liquidity.
- Renegotiation and cancellation.
- Financing support from suppliers.
- Consequences of weak product demand.

Long compute commitments can be debt-like burdens for young firms with unstable revenue.

Weak monetization can transmit through:

**Product shortfalls → contract renegotiation or breach → underused infrastructure → fewer supplier orders**

Circular investment or customer rescue may protect the supplier’s own revenue.

### 7.5 Test aggregate expectations

Individually plausible success stories can exceed the market in combination.

His **2026-08-20** examples included:

- Anthropic at **$2 trillion**, 30% after-tax margin and 10% capital cost requiring about **$1.2 trillion mature revenue in ten years**, or **$2 trillion in fifteen**.
- Combined AI pricing of **$5 trillion** at 20% margin requiring approximately **$5 trillion revenue in ten years**, or more than **$8 trillion in fifteen**.

Do not confuse transformative technology, a large market, a successful company and an attractive security price.

---

## 8. Market and macro frameworks

### 8.1 Explain rates through their economic causes

A working diagnostic is:

\[
Fundamental\ nominal\ rate
\approx Expected\ inflation+Expected\ real\ growth
\]

Distinguish:

- Inflation-driven rate increases.
- Real-growth-driven increases.
- Safe-haven demand.
- Credit repricing.
- Policy rates.
- Traded long-term yields.

The Fed directly controls the overnight federal funds rate. Its influence on long-term market rates is constrained by fundamentals and credibility.

### 8.2 Carry macro assumptions through the whole valuation

| Shock | Operating effects to model | Financing and valuation effects |
|---|---|---|
| Higher inflation | Pricing, wages, inputs, working capital, replacement investment | Nominal rates, premiums and debt burden |
| Stronger real growth | Demand, utilization and profits | Higher rates can coexist with lower ERP |
| Recession | Revenue, margins, reinvestment and cash burn | Defaults, spreads and financing access |
| Tariffs | Sales, sourcing, production, relocation and retaliation | Country exposure, growth and uncertainty |
| War | Infrastructure, energy, trade and regional capital flows | Sovereign spreads, currency and survival |
| Disinflation | Slower nominal revenue and cost growth | Lower rates without guaranteed equity upside |

A tariff can raise the price level once without producing persistent inflation. Higher rates can lower, leave unchanged or increase equity value as operations adapt.

### 8.3 Conditional index valuation

**2018-03-02 S&P 500 scenarios**

| Narrative | Main assumptions | Value |
|---|---|---:|
| Base | Inflation about 2%; Treasury about 3.5%; ERP 5% | 2,610 |
| Low growth | Treasury 2.5%; earnings growth 3.03%; ERP 5.5% | 2,250 |
| Higher inflation | Inflation 3%; ERP 6% | 2,133 |
| Accelerating real growth | Near-term earnings growth 8%; Treasury 3.5%; ERP about 4.5% | 3,031 |

These were conditional steady-state values, not dated convergence targets.

**2023-01-21**

- Rapid disinflation to 1–2%, falling yields and no recession: **4,311**.
- Persistent inflation and severe recession: **3,212**, with 2023 and 2024 earnings 20% and 10% below forecasts.
- The central fair-value model used a **5% required premium**, distinct from the market-implied **5.94%**.
- The adverse scenario was not a price floor.

### 8.4 Cross-asset compensation

Compare equity ERP, corporate default spreads and property cap-rate spreads against their underlying risks.

**2024-03-28**

\[
1.61\%\ Baa\ spread\times2.03
=3.27\%\ benchmark\ ERP
\]

Direct implied ERP was **4.60%**.

This is a secondary consistency check. It does not mechanically establish which market is wrong.

VIX measures option-implied volatility, not long-term equity-risk compensation.

### 8.5 Breadth, concentration and index construction

Separate:

- Capitalization-weighted returns.
- Equal-weighted or median-stock returns.
- Existing-company gains.
- New-listing capitalization.
- Earnings aggregates.
- The proportion of companies improving.

Capitalization weighting measures changes in aggregate equity value. Equal weighting better describes the average stock. Share-price weighting lacks a sound economic basis.

The **2026-10-08** analysis showed why this matters: aggregate earnings rose sharply while more than half of companies had declining income. Supplier profitability and builder cash outflows also moved differently.

### 8.6 Test timing through executable payoffs

A timing claim needs:

- Metric.
- Threshold.
- Allocation change.
- Instrument.
- Re-entry rule.
- Feasible holding period.
- Costs, taxes and missed gains.
- Fixed comparison portfolio.

**2025-10-06 CAPE test**

A strategy moved to 80% or 40% equities when CAPE differed by 25% from its preceding 50-year median.

It lagged fixed 60/40 by:

- **0.04 percentage points annually** over the preceding century.
- **0.41 points annually** during 1975–2024.

Alternative thresholds, allocation responses and monthly frequency did not establish added value over the preceding 50 years.

Predictive association is not an executable profit.

---

## 9. Checklists before making a call

### 9.1 Before assigning intrinsic value

- [ ] Identify the cash-flow claim.
- [ ] State the business narrative.
- [ ] Identify the economic life-cycle stage.
- [ ] Define the market and attainable share.
- [ ] Reconcile margins with competition and pricing.
- [ ] Fund growth and margin improvement.
- [ ] Reconstruct material accounting distortions.
- [ ] Model taxes and loss carryforwards.
- [ ] Match claims, currency, timing and discount rates.
- [ ] Specify maturation, survival and recovery.
- [ ] Reconcile cash, debt, obligations, options and shares.
- [ ] Reverse-engineer the market price.
- [ ] Identify the evidence that would change the story.

### 9.2 Before accepting a high-growth narrative

- [ ] Does the market exist as paying demand?
- [ ] What must competitors lose?
- [ ] Do combined company expectations fit the market?
- [ ] Are scale, price and margins jointly feasible?
- [ ] Which expenses grow more slowly than revenue?
- [ ] What investment precedes revenue?
- [ ] When do operating profit and free cash flow turn positive?
- [ ] How much new capital is needed?
- [ ] Does financing preserve survival?
- [ ] Are exceptional outcomes being treated as probable?

### 9.3 Before buying after a collapse or scandal

- [ ] Compare price damage with value damage.
- [ ] Separate temporary costs from lasting operating damage.
- [ ] Diagnose repairability.
- [ ] Identify stakeholder incentives to stay or leave.
- [ ] Include fines, litigation, repairs and lost business once.
- [ ] Recalculate debt service and financing access.
- [ ] Distinguish ordinary undervaluation from distressed-equity optionality.
- [ ] Revalue independently of purchase cost.
- [ ] Establish a position size that can survive further divergence.

### 9.4 Before a debt or payout recommendation

- [ ] Choose investments before distributions.
- [ ] Use current debt costs and marginal taxes.
- [ ] Recalculate equity risk as leverage changes.
- [ ] Match maturity, currency and payment sensitivity to assets.
- [ ] Test principal maturities and refinancing.
- [ ] Include customer, supplier and employee effects of distress.
- [ ] Calculate FCFE.
- [ ] Reconcile reserves, accumulated cash and target leverage.
- [ ] Check displaced investment and survival liquidity.
- [ ] Separate payout flexibility from tax effects.
- [ ] Compare repurchase price with intrinsic value.
- [ ] Separate aggregate value from transfers between shareholders.

### 9.5 Before buying, holding, selling or shorting

- [ ] Apply the current-price/current-value test symmetrically.
- [ ] Ignore purchase cost except for actual taxes.
- [ ] Question the valuation before declaring the market wrong.
- [ ] Separate valuation confidence from convergence confidence.
- [ ] Fit the holding period to actual cash needs.
- [ ] Include employment and human-capital exposure.
- [ ] Check concentration and common macro risks.
- [ ] Count option exposure as leverage.
- [ ] Balance safety margins against missed opportunities.
- [ ] Require a convergence mechanism and executable edge before shorting.
- [ ] Prepare price triggers before turbulence.
- [ ] Update at least annually and after material shocks.

### 9.6 Before accepting empirical evidence

- [ ] Use a representative universe.
- [ ] Retain failed and acquired firms.
- [ ] Distinguish aggregates, medians and profitable subsets.
- [ ] Match benchmarks and investment styles.
- [ ] Include fees, taxes, liquidity and leverage.
- [ ] Follow winners forward.
- [ ] Separate realized outcomes from private marks.
- [ ] Inspect dispersion, tails and dominant winners.
- [ ] Test structural continuity before mean reversion.
- [ ] Separate causal mechanisms from correlation.

---

## 10. Worked applications

### 10.1 Secure Mail: financing changes cash and survival — 2009-05-01

The operating story required years of investment before distributable cash:

- Revenue: $55 million in 2009 to $1.751 billion in 2018.
- Market share: 0.50% to 10%.
- Target margin: 13%.
- Sales-to-capital: 1.95, with a one-year investment lag.
- Earnings positive in 2012.
- FCFF negative through 2017.

The financing bridge:

\[
\$106.54m\ operations+\$5m\ cash
=\$111.54m\ pre\text{-}money
\]

Retaining $30 million financing:

\[
\$111.54m+\$30m=\$141.54m
\]

If financing also reduced failure probability from 40% to 30%, value became **$154.29 million**.

**Reusable lesson:** Separate cash added from the value of improved survival.

### 10.2 Las Vegas Sands: the failure assumption changes the investment — 2009-06-01

The survival-conditional equity estimate was **$8.21 per share**. Liquidation left common equity nothing.

Using bond-implied distress of 76.66%:

\[
\$8.21\times23.34\%
\approx\$1.92
\]

Using rating-based distress of 28.25%:

\[
\$8.21\times71.75\%
\approx\$5.89
\]

The February 2009 price was **$4.25**.

Separate frameworks produced **$3.28 APV value** and **$4.67 equity-option value** under their own assumptions.

**Reusable lesson:** Identify whether the disagreement concerns operating recovery, failure probability, debt value or contingent equity upside.

### 10.3 LinkedIn: the denominator and rights can dominate — 2011-05-19 to 2011-05-20

The initial **$47** estimate used **43.31 million shares**.

The corrected allocation used:

- Approximately $2 billion equity.
- 94.5 million shares.
- Value: **$21.51**.
- A 5% voting adjustment: **$20.57**.
- Approximately 17 million options, with a $15 average strike: about **$20** common-share value.

The market price was in the mid-$80s on May 19.

**Reusable lesson:** Complete the ownership bridge before interpreting a precise per-share estimate.

### 10.4 Apple: value confidence does not require averaging down — 2013-02-07

- DCF value: **$608**.
- Price: **$440**.
- Gap: **$168**.
- Approximately 94% of 100,000 simulations indicated undervaluation.
- He expressed the result as approximately 90% probability.
- Portfolio exposure was capped at **10%**.

He had bought at $500 but did not plan to add. Near-term convergence confidence remained low.

**Reusable lesson:** Valuation, ownership, position size and willingness to add are separate decisions.

### 10.5 JPMorgan: reverse P/B into profitability — 2012-06-17

Inputs:

- P/B: **0.73×**.
- Stable growth: **1.5%**.
- Equity cost: **9%**.

From:

\[
P/B=\frac{ROE-g}{k_e-g}
\]

Solve:

\[
ROE=(P/B)(k_e-g)+g
\]

\[
ROE=0.73(9\%-1.5\%)+1.5\%
\approx6.98\%
\]

Pre-loss latest-year ROE was **10.34%**. His conservative value was near **$46 versus $35**.

**Reusable lesson:** Translate apparent cheapness into the performance already embedded in price.

### 10.6 Volkswagen: separate scandal costs from franchise destruction — 2015-10-01

The conservative case included:

- Maximum EPA penalties: **€16.07 billion**.
- Other fines: **€10 billion**.
- Recall and legal costs: **€4 billion**.
- Five years of 20% annual operating-income losses.
- 50% deductibility of relevant costs.

Conservative equity value was **€52.5 billion** versus **€48 billion capitalization**. He bought ordinary shares on September 30.

**Reusable lesson:** A large scandal cost does not determine whether the price decline was sufficient.

### 10.7 Deutsche Bank: rebuild capital before paying owners — 2016-10-06

The model included:

- $10 billion capital reduction.
- Two loss-making years.
- Regulatory-capital rebuilding.
- Four negative-FCFE years.
- Year-five ROE: **5.85%**.
- Year-ten ROE and equity cost: **9.44%**.
- Separate 10% rescue probability wiping out equity.

Value after dilution:

\[
\$22.97
\]

After catastrophic-loss adjustment:

\[
\$22.97\times90\%\approx\$20.67
\]

October 4 price: **$13.33**. He bought at the October 5 opening.

**Reusable lesson:** Financing dilution and catastrophic failure are separate adjustments.

### 10.8 Facebook: update the scandal economics independently of price — 2018-04-10

The revised model used:

- Approximately 20% annual revenue growth for five years.
- $1.5 billion lost revenue in the following year.
- $1 billion FTC fine.
- Adjusted margin falling from 57% to 42%.

Value was approximately **$181**, with a **$179 median**, versus **$155 on April 3**. Simulations showed **30% probability of overvaluation**.

He reported renewed ownership on April 7.

**Reusable lesson:** A purchase can remain attractive after reducing growth, margins and expected cash flows.

### 10.9 Tesla: lower percentage growth can preserve terminal scale — 2023-01-26 and 2023-02-02

The valuation used:

- 2022 revenue: approximately **$81 billion**.
- Five-year annual growth: **24%**.
- Growth fading toward **3.47% in 2032**.
- Terminal revenue: approximately **$412 billion**.
- Operating margin: **17.93% → 16%**.
- Capital cost: **10.15% → 9%**.

Value was **$130**, simulation median **$120**, versus **$143 on January 25**.

The November-2021 estimate was approximately **$190 in January-2023 share units**. Higher capital costs reduced value despite a strong operating forecast.

A recession path of 15% growth in 2023 and 33% in 2024 produced almost the same value if the business recovered.

**Reusable lesson:** Preserve share units and terminal scale; distinguish temporary timing changes from permanent economic damage.

### 10.10 Adani: a large decline can leave substantial overvaluation — 2023-02-04 and 2023-02-27

Adani Enterprises:

- Initial price: **₹3,858**.
- Subsequent price: **₹1,531**.
- Intrinsic value: approximately **₹945**.
- Actual debt: **413,443 million**.
- Estimated optimal debt: **185,309 million**.

The valuation used optimistic operating assumptions without relying on fraud allegations. Opacity, cross-holdings, intragroup transfers and political dependence required additional purchase protection.

**Reusable lesson:** Diagnose operating value and financing practice separately from allegations and price momentum.

### 10.11 Amazon: justify persistent terminal excess returns — 2024-02-15

- Value: **$146.67 per share**.
- Price: **$169**.
- Price premium to value: **15.23%**.
- Initial WACC: **8.6%**.
- R&D life: **three years**.
- No separate failure adjustment.
- Terminal new-investment ROC: **15%**.
- Long-term capital cost: **8%**.

He allowed sustained excess returns because entry barriers supported them. Sustainable geographic tax benefits were retained.

**Reusable lesson:** Depart from the default competitive fade only when the business story supports it.

### 10.12 Intel, Walgreens and Starbucks: different problems require different calls — 2024-09-09

| Company | Operating test | Call |
|---|---|---|
| Intel | 3% growth; 25% operating margin; $23.70 value | Bought at $18.89 |
| Walgreens | 1.88% margin; at least 4% needed to support value above $8.77 | Avoided |
| Starbucks | About $91 required an unlikely growth-margin combination | Demanded a more credible narrative |

Intel did not need to displace Nvidia or TSMC to justify the purchase. Familiarity and a falling price did not repair Walgreens’ structural economics.

### 10.13 Nvidia: reverse market capitalization into joint requirements — 2025-12-03

Using November 20 pricing:

- Capitalization: approximately **$4.3 trillion**.
- Required 2030 revenue: **$589–590 billion**.
- Current revenue: approximately **$187 billion**.
- Required growth: **25.8%**.
- Net margin: approximately **53%**.
- ROE: approximately **64%**.
- Interim cash yield: **2%**.
- Stable growth: **4%**.

He judged the joint outcome plausible but not probable.

**Reusable lesson:** Reachable revenue does not make simultaneous exceptional profitability and capital productivity probable.

### 10.14 SpaceX: value segments, then rebuild the financing bridge — 2026-06-04 and 2026-08-10

Operating targets:

| Segment | Revenue target | Operating margin |
|---|---:|---:|
| Launch | $70 billion | 45% |
| Connectivity | $120 billion | 60% |
| xAI | $160 billion | 25% |
| Expansion businesses | $50 billion | Separate economics |

The bridge included approximately:

- Operating assets: **$1.22 trillion**.
- Cash: **$25 billion**.
- Debt: **$22.9 billion**.
- Retained IPO cash: **$75 billion**.
- Additional issuance and restricted-stock claims.

Equity value was approximately **$1.25–1.30 trillion**, with the blog conclusion giving **$1.25–1.35 trillion**, or about **$100 per share**.

He rejected the **$1.8 trillion/$135** offering. On August 10, he would consider buying below $100 and allocate **5% at $80**.

**Reusable lesson:** Uncertainty can change position size rather than requiring avoidance.

### 10.15 Anthropic: preserve the revenue story while changing reinvestment and regulation — 2026-11-03 to 2026-11-09

The November 3 story included:

- Long-term annual revenue: **$1 trillion**.
- Premium mix: **75% at about 40% margin**.
- Mass-market mix: **25% at about 10% margin**.

\[
0.75(40\%)+0.25(10\%)=32.5\%
\]

After a five-point regulatory deduction:

\[
32.5\%-5\%=27.5\%
\]

Other inputs:

- Sales-to-capital: **3.0**.
- Capital cost: **9.74%**, moving toward **9.13%**.
- Separate failure probability: **10%**.
- Compute obligations: approximately or just over **$450 billion**.
- Present value of identified obligations: approximately **$373 billion**.
- Next-two-year payments: approximately **$70 billion/$76 billion**.
- Current cash: **$114 billion**.
- Expected post-IPO cash: above **$200 billion**.
- Equity value: approximately **$1.45 trillion**.

The November 9 update retained the $1 trillion revenue target but changed:

| Input | November 3 | November 9 |
|---|---:|---:|
| Incremental sales/capital | 3.0 | 2.5 |
| Regulatory margin deduction | 5 points | 7.5 points |
| Mature operating margin after deduction | 27.5% | 25.0% |
| Equity value | About $1.45 trillion | About $1.25 trillion |

At the same incremental revenue growth, changing sales-to-capital from 3 to 2.5 requires **20% more reinvestment**:

\[
\frac{\Delta Revenue/2.5}{\Delta Revenue/3}=1.20
\]

Harder data-center construction raised expansion costs. Secured capacity could simultaneously become a competitive barrier.

**Reusable lesson:** A bullish revenue narrative can survive while lower margins and heavier reinvestment materially reduce equity value.

---

## 11. Portfolio implementation and analytical updates

### 11.1 Separate three convictions

Before concentrating or borrowing, establish:

1. Conviction about value.
2. Conviction that mispricing will correct.
3. Conviction that correction occurs within the feasible holding period.

Leverage can destroy the investment before the first conviction pays off. Options also create leverage.

His **2026-03-24** personal discipline was roughly three dozen stocks, a strict **15% position cap** and examining trades two or three times before acting.

His **2026-11-03** Anthropic illustration favored ownership among **20–25 stocks**, rather than committing an entire $1 million portfolio.

Money needed within one to six months belongs in cash.

### 11.2 Use protection without duplicating conservatism

Earlier margin-of-safety illustrations included:

- **2011-04-16:** 20% for Con Ed; 40% for Google or Apple.
- **2012-06-12:** 30%, 40% or 50% depending on uncertainty.
- **2016-05-03:** paired 15% purchase and sale thresholds as illustrations.

On **2016-05-03**, he stated that he had never formally used a margin of safety.

The enduring test is whether protection already exists in the valuation, diversification and position size. Larger discounts reduce mistaken purchases but increase missed opportunities and cash drag.

### 11.3 Prepare actions before a correction

Keep company values and purchase triggers ready. Standing limits reduce impulsive decisions.

On **2026-11-09**, his staged-sale example was **one-quarter of holdings at each correction**. It was an implementation example, not a claim to identify the bottom.

His Nvidia position had been sold completely in four installments over the preceding three years, with the final sale earlier in 2026. He remained willing to buy again at an attractive price.

### 11.4 Preserve the framework while revising its inputs

The important changes across his calls are operational:

- **After 2008:** Replace the fixed 4% ERP with changing implied compensation.
- **2009-06-01:** Permit persistent inadequate terminal returns and contraction.
- **2011-04-29:** Reject automatic small-cap additions in intrinsic valuation.
- **2016-05-03:** Emphasize the opportunity cost of formal safety margins.
- **2016-11-30:** Use negative growth more often for pressured businesses.
- **2025-07-31:** Separate US sovereign risk from the default-free dollar rate and Aaa baseline.
- **2026-07-15:** Replace preliminary country-premium inputs with corrected estimates.
- **2026-11-09:** Reduce Anthropic value through regulation and reinvestment without abandoning its revenue target.

The reusable discipline is to own the story, inputs, calculations and numerical value—and revise them when the economics change.