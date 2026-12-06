---
title: "Prospect Theory and Stock Returns: An Empirical Test"
authors: Barberis, Mukherjee, Wang
year: 2016
venue: Review of Financial Studies 29(11), 3068–3107 (Tier 1)
url: https://doi.org/10.1093/rfs/hhw049 — versions read: https://nicholasbarberis.github.io/bmw17b.pdf (published) and https://www.runi.ac.il/media/x1nfgc3h/prospect-theory-and-stock-returns-an-empirical-test.pdf (November 2014 working paper)
citations: 347 (Crossref is-referenced-by-count, checked 2026-12-06; the Semantic Scholar DOI endpoint returns "Paper with id DOI:10.1093/rfs/hhw049 not found" for this real, Crossref-indexed DOI — the failure mode `research/README.md` records for 2026-10-01)
sample_period: July 1931 – December 2010 (US, CRSP); the international Datastream sample's dates are not stated in the published text
markets: US (NYSE/NASDAQ/Amex) plus forty-six other national stock markets, all returns in USD
tier: A
validation_overlap: false
published_post_2018: false
---

Both versions read **in full** and compared. The published RFS text (143 KB of extracted text,
949 instances of `" the "`) and the November 2014 working paper (140 KB, 904) agree on every
claim used below; where they differ the note follows the **published** version and says so. The
working paper carries no quotation restriction. Access cost two requests, both first-try: the
author's own flat GitHub Pages directory `nicholasbarberis.github.io/<slug>.pdf` served the
typeset published article, and `runi.ac.il/media/<hash>/<title-slug>.pdf` served the working
paper. This is the 2026-09-18 faculty-page lesson and the 2026-10-13 `robjhyndman.com/papers/`
lesson again, now on a `github.io` host: **for a prolific finance author, try the author's own
site before the publisher, and expect a flat directory of short slugs.**

Per this folder's anti-lookahead rules, **no return, alpha, `t`-statistic or coefficient from
either version is recorded here**, including the US sample's, which ends in 2010 and could have
been recorded. Only signs, orderings, monotonicity and the qualitative robustness pattern are.

## Mechanism

The hypothesis has two stages, and the paper is careful that both are assumptions rather than
derivations.

**Stage 1 — representation.** When thinking about allocating money to a stock, many investors
mentally represent the stock *by the distribution of its past returns*. The paper's argument for
this is institutional rather than psychological: a price chart is what appears "front and center"
when an investor looks a stock up, investment handbooks (the Value Line Survey is the named
example) present a chart spanning on average "very approximately, five years", and on such a
chart daily and weekly fluctuations are not discernible while **monthly** ones are. A literature
on passive acceptance of the representation one is handed does the rest. So the represented
object is *the distribution of monthly returns over the past five years* — a choice the authors
stress is pinned down by the format of the charts and not by fit.

**Stage 2 — valuation.** The investor evaluates that distribution by **cumulative prospect
theory** (Tversky–Kahneman 1992), not by expected utility. Its four departures matter in
different degrees here:

- *gains and losses, not wealth levels* — the value function takes the return as its argument;
- *loss aversion* — a kink at the origin, severity `λ`; this makes a high-dispersion
  distribution unappealing;
- *diminishing sensitivity* — concave over gains, convex over losses, curvature `α`; the
  authors state this "plays a very minor role in our results" because the experimentally
  estimated curvature is mild, so `v(·)` is nearly piecewise-linear;
- *rank-dependent probability weighting* — `w⁺`, `w⁻` with parameters `γ`, `δ`; its consequence
  is that **the tails of whatever distribution the agent faces are overweighted**, which makes a
  positively skewed distribution appealing.

A stock whose past return distribution scores high under this functional is over-weighted by such
investors, becomes over-priced, and therefore earns a **low** subsequent return. The prediction
is a **negative** cross-sectional relation between the prospect theory value of a stock's past
returns and its subsequent return. The paper formalises it in a mean-variance-plus-prospect-theory
economy (its Proposition 1) rather than asserting it.

To a first approximation the functional is *increasing in the distribution's mean, decreasing in
its standard deviation (via loss aversion), and increasing in its skewness (via probability
weighting)* — three forces, and the first two of which the lab has separately measured and
closed, which is the whole reason the composite is a distinct object and not a relabel. See
"Implementability here".

## Construction recipe

Enough to implement without re-reading the paper.

1. **Window.** For each name, at each month end, take the **previous 60 monthly returns**. A name
   with any missing monthly return in the past five years is excluded (the paper's own filter in
   the international sample).
2. **Benchmarking.** Use returns **in excess of the value-weighted market return** in the
   benchmark specification. The paper's reason is that an investor reading a chart knows roughly
   how the market did over the same window, so a decline against a falling market does not read
   as a loss. Raw returns, excess-of-risk-free returns and excess-of-own-sample-mean returns are
   reported to give similar results.
3. **Empirical distribution.** Sort the 60 excess returns ascending and assign each probability
   `1/60`. Index the `m` negative ones `r₋ₘ … r₋₁` and the `n = 60 − m` positive ones `r₁ … rₙ`.
4. **Value function** (Tversky–Kahneman 1992, their equation 5):
   `v(x) = x^α` for `x ≥ 0`, `v(x) = −λ(−x)^α` for `x < 0`.
5. **Probability weighting functions** (their equation 6):
   `w⁺(P) = P^γ / (P^γ + (1−P)^γ)^(1/γ)`, `w⁻(P) = P^δ / (P^δ + (1−P)^δ)^(1/δ)`.
6. **The characteristic.** With `TK` denoting the stock's prospect theory value,

   `TK = Σ_{j=−m}^{−1} v(r_j)·[ w⁻((j+m+1)/60) − w⁻((j+m)/60) ]`
      `+ Σ_{j=1}^{n}  v(r_j)·[ w⁺((n−j+1)/60) − w⁺((n−j)/60) ]`

   i.e. each sorted return is weighted by the **difference of the weighting function evaluated at
   two adjacent cumulative ranks**, downward from the bottom for losses and downward from the top
   for gains. Nothing is fitted.
7. **Parameters — fixed, not estimated.** `α = 0.88`, `λ = 2.25`, `γ = 0.61`, `δ = 0.69`, the
   Tversky–Kahneman (1992) median-subject experimental estimates. The authors emphasise that
   using the theory's own functional forms *and* its own parameter values is the point: they have
   "tied [their] hands", so the construction carries no in-sample tuning. Later experimental
   estimates (Gonzalez–Wu 1999; Abdellaoui 2000) are reported as similar.
8. **Sort direction.** `TK` predicts with a **negative** sign, so the **long leg is the LOWEST
   `TK` decile** and the short leg the highest. The paper reports all ten decile levels (excess
   return, four-factor alpha, five-factor alpha, DGTW characteristic-adjusted return), on both an
   equal-weighted and a value-weighted basis, so the **long-leg-only level is available and not
   only the spread**. Alphas decline **near-monotonically** from the lowest to the highest `TK`
   decile — which matters for a lab whose constructions are quantile cuts rather than spreads.
9. **Rebalance cadence.** Monthly re-sort; the decile returns are measured over the next month.
10. **Order-independence.** `TK` does not depend on the order in which the 60 returns occurred.
    A recency-weighted variant was tried and is reported as qualitatively similar.

**Variants the paper reports as giving similar results** — useful because they are the knobs a
replication would otherwise burn trials on: windows of 3, 4 or 6 years instead of 5; the three
benchmarking choices in (2); excluding stocks priced below $5; and (in the working-paper version
only, dropped from the published Table 4) the Prelec (1998) probability-weighting form.

**Which component carries the result.** Turning features off one at a time (their Tables 11/12 in
the working paper) points at **probability weighting**: specifications retaining it are the
significant ones, and significance drops markedly when it is removed while loss aversion and
curvature are kept. Varying `γ`, `δ` shows the result holds for values **below 1** (tail
*over*-weighting) and degrades for values above 1 (tail *under*-weighting). The authors label this
evidence "tentative", noting that comparing `t`-statistics across specifications is not a formal
test. So the live limb of the mechanism is the same limb as the lottery literature's — but the
*statistic* is not a single extreme realisation; see below.

## Robustness evidence (qualitative only)

- **Subperiods.** The predicted sign holds in both halves of the US sample split at mid-1963,
  more strongly for equal-weighted returns.
- **Controls, linear.** In Fama-MacBeth regressions `TK` keeps significant predictive power with
  size, book-to-market, short-term reversal, momentum, long-term reversal, Amihud illiquidity and
  idiosyncratic volatility included. The **past month's return takes a substantial bite out of the
  magnitude**; the other controls leave it largely unaffected. Standard errors are Newey-West
  with 12 lags, which the authors describe as conservative.
- **Controls, non-linear.** Quintile-within-quintile double sorts against each of REV, ILLIQ,
  LT REV, IVOL, MAX, past skewness, expected idiosyncratic skewness and coskewness leave the
  low-minus-high `TK` leg's sign and significance intact. This is the check that matters most for
  this lab, because a linear control cannot kill a characteristic that is a non-linear functional
  of the same inputs.
- **The alternative valuation stage is a null.** Replacing `TK` with the **expected (power)
  utility** value `EU` of the same 60-month distribution, for `θ` from 0.5 to 10, produces **no
  predictive power** once the known predictors are controlled for. So the result is not "any
  weighting of past returns predicts returns" — it is specific to the prospect-theory weighting.
  (Those results are reported as available on request, not tabulated.)
- **Multiple testing.** Addressed explicitly: the authors invoke Harvey–Liu–Zhu's own carve-out
  for tests heavily constrained by prior theory, and then run the **forty-six-market out-of-sample
  test** as the direct answer rather than resting on the carve-out.
- **International.** Market-by-market quintile sorts in forty-six markets, in USD, adjusted by
  local, global and international (Hou–Karolyi–Kho eight-factor) models. **80–90% of markets
  produce the predicted sign**, and for equal-weighted returns the effect is significant in a
  strong majority. Both active and delisted stocks are included, non-common stocks are filtered
  out, cross-listings counted once in the home market, and returns winsorised at +100%/−95%.
- **The skip-month, and this is the one asymmetry worth carrying.** In **US** data a non-trivial
  fraction of `TK`'s predictive power arrives in the **first** month after formation, and the
  magnitude declines when a month is skipped. **Internationally the decline is much smaller** —
  the predicted sign survives skipping a month in the vast majority of markets, significantly so
  in more than half. The authors therefore decline to lean on the first-month component. For a
  lab that fills at the next real close, the international reading is the relevant one.
- **Equal- versus value-weighting.** The effect is **larger equal-weighted**, as the mechanism
  predicts, **but significant value-weighted too**. Two checks guard the equal-weighted numbers
  against the Asparouhova–Bessembinder–Kalcheva bias: a return-weighted variant, and a
  value-weighted computation that drops the four highest market-capitalisation deciles. Both
  retain significance.
- **Limits to arbitrage — the finding that discounts this for this panel.** `TK`'s predictive
  power is **stronger among small-cap, illiquid, high-idiosyncratic-volatility and
  low-institutional-ownership stocks**. The *published* version establishes this through the
  **signs of four interaction terms** in a Fama-MacBeth regression (`TK × Size`, `TK × Illiq`,
  `TK × Ivol`, `TK × Institutional holding`); a double-sort version is mentioned in a footnote as
  consistent but is **not tabulated**, the working paper's standalone double-sort table having
  been cut. **Consequence for criterion (iii): the paper reports the long-leg level for the full
  cross-section, and does NOT report it for a large-cap-only subsample.** The direction of the
  interaction is known; the level at the large-cap end is not.
- **What low-`TK` stocks look like.** The long leg co-moves with small stocks, value stocks and
  **low**-momentum stocks, and the low-minus-high leg is about as volatile as a value-minus-growth
  leg. Stocks within a `TK` decile co-move with each other beyond the three Fama-French factors.
- **Known decay / replication status.** No independent replication of the `TK` characteristic was
  found in this session's searches, and the characteristic does not appear in the large replication
  audits this folder already holds (Hou–Xue–Zhang; Jensen–Kelly–Pedersen). **Treat the effect as
  Tier-A-sourced but once-measured**: the forty-six-market test is the authors' own out-of-sample
  evidence, not a third party's.
- **Not an explanation of size or value.** Tested and reported negative: controlling for `TK` does
  not shrink the size or book-to-market coefficients materially, so the backward-looking
  representation does not account for those two premia.

## Implementability here

**Admissible, and it is the first signal object in many sessions that is.** Against the
[2026-09-17] acceptance criterion: (i) it predicts a **cross-sectional first moment**; (ii) it is
computable from **daily closes alone** — monthly returns aggregate from the close panel and the
market proxy can be an ETF id, which the hindsight guard permits; (iii) **all ten decile levels
are reported**, equal- and value-weighted, so the long-leg-only level is in hand; (iv) the
formation window is **60 months**, far beyond 63 days; (v) **the object is not one of the
thirty-five** in the `#507` audit, and the detector says so rather than my judgement — across all
354 prior notes and `SUMMARY.md`, `Mukherjee` **0**, `rank-dependent` **0**,
`prospect-theory value` **0**, `PT value` **0**, `TK value` **0**, `narrow framing` **0**,
`gain-loss utility` **0**, `probability weighting` **2** (both passing mentions, in the MAX note
and the aggregate-tail-risk note), `cumulative prospect` **2** (the MAX note and the
salience-theory note, each citing CPT as a *rationale* for a different statistic),
`Barberis` **2** (same two neighbourhoods). The adjacent objects are filed and this is not one of
them: **MAX** is one extreme realisation in one month, **Skew** is a third central moment,
**salience theory** (Bordalo–Gennaioli–Shleifer; Cosemans–Frehen, filed 2026-09-20) distorts by
*context* rather than by rank and makes different predictions, **CGO** (filed 2026-09-19) is a
reference-point statistic, and **EU** on the same window is measured here to be a null. `TK` is a
rank-dependent non-linear functional of the **whole** 60-month distribution.

**Cost and turnover: this is the cheap end.** A 60-month formation window re-sorted monthly is
about as slow-moving a characteristic as this lab has looked at, so the turnover gate should not
bind the way it does on the reversal-adjacent constructions. Cheap to compute: no optimisation,
no covariance matrix, no fit, no `random_state` — and so nothing for `causality_check` to catch
beyond ordinary windowing. The functional is `O(60 log 60)` per name per rebalance.

**The three discounts, stated before any hypothesis is written.**

1. **The limits-to-arbitrage interaction points away from this panel.** The effect is documented
   stronger where arbitrage is weaker — small, illiquid, high-IVOL, low-institutional-ownership
   names. This panel is nine **large-cap national indices**: the highest-institutional-ownership,
   most-liquid corner of the global cross-section, i.e. precisely the corner where the paper
   expects the weakest effect. Under `research/README.md`'s own rule this is a **discount, not an
   exclusion**: the mechanism is not *localised* to small caps — it is significant
   value-weighted and after excluding sub-$5 stocks — so a null here is informative, unlike a
   null on a mechanism the panel excludes by construction. But the honest prior is attenuation,
   and the paper does not report the large-cap-subsample level that would quantify it.
2. **The long leg is low-past-return by construction, and this lab has a standing screen for
   exactly that.** `TK` is positively correlated with REV, MOM and LT REV, and the paper's own
   decile table has all three rising **monotonically** from `TK` decile 1 to decile 10. So buying
   the low-`TK` decile means buying names with low past returns at every horizon the lab has
   already measured. `experiments/learnings.md` (2026-09-01) names this pattern twice —
   52-week-high proximity and close-location value, both "reversal wearing a label" — and
   instructs: *screen any such proposal against reversal before writing a file*. **Run that
   screen first.** The paper's defence is real but is not a substitute for the lab's own
   measurement: controlling for REV and LT REV linearly, and double-sorting on each, leaves `TK`
   significant, while REV does take a substantial bite out of the magnitude.
3. **The volatility confound is NOT the usual one, and this is the subtlety that makes the
   object worth a trial rather than a deletion.** The naive reading — loss aversion punishes
   dispersion, so low `TK` means high volatility, so this is the closed low-volatility anomaly
   inverted — **is wrong on the paper's own decile table.** Past volatility (beta, IVOL, and the
   standard deviation of 60-month returns) falls monotonically from `TK` decile 1 to decile 8,
   then **rises** in decile 9 and **rises sharply** in decile 10, so that decile 10 is *more*
   volatile than the average stock. The relation is **U-shaped, not monotone**, and the authors
   state outright that *the volatility of decile 1 is not very different from the volatility of
   decile 10*. A long-short `TK` leg is therefore close to volatility-neutral at the extremes,
   which is not true of any width measure the `range-variance` screens closed. The reason is that
   decile 10 is where past return, volatility and skewness trade off most attractively to a
   prospect-theory agent: high past return, high past skewness, slightly-above-average
   volatility.

**The free screen to run before spending a trial, and it is three rank correlations.** On one
train rebalance date, over eligible names, compute `TK` and report: (a) `spearman(TK, trailing
63-day return)` and `spearman(TK, trailing 252-day return)` — the reversal screen `learnings.md`
mandates; (b) `spearman(TK, trailing 252-day volatility)` **and** the decile-by-decile mean of
that volatility, because the paper's claim is a **U-shape** and a single rank correlation cannot
distinguish a U-shape from a null; (c) `spearman(TK, MAX(5))` and `spearman(TK, 60-month
skewness)`. The object is worth a trial only if (b) reproduces the non-monotone shape — if
volatility instead falls monotonically across `TK` deciles on this panel, `TK` is the
low-volatility anomaly in costume and the lab has closed that in five reproductions. This costs
no trial and no holdout look.

**Construction choices this panel forces, and the defensible answer to each.**

- *Monthly returns from a daily close panel.* Use month-end closes from `prices`; a name's 60
  monthly returns need 61 month-ends of real prints. Under protocol v2 a column exists only once
  the name has been eligible, so **the 60-month window is the binding minimum-history screen on
  this panel** and will be much more severe than the 252-day screens the lab has used. That makes
  `#574` (the minimum-history census) a **precondition** on this candidate rather than an
  independent item: a 60-month requirement on a point-in-time large-cap panel selects on listing
  age, which `notes/2026-09-13-listing-age-as-a-level-effect.md` measures to be a level effect.
  Shorten to the paper's own 3-year variant if the census says the 5-year screen drops too much
  of the panel.
- *The market return in step 2.* The paper's benchmark subtracts the value-weighted market. On
  this panel the honest analogues are the **equal-weight eligible pool's own return** (which is
  also the v3 skill benchmark, so the characteristic and the yardstick share a series — say so)
  or a broad ETF id. The paper reports **raw returns and excess-of-own-mean as similar**, so the
  cheapest defensible choice is raw returns, and the choice should be pre-registered rather than
  tried three ways.
- *Region.* `TK` built on excess-of-global-market returns mixes an FX component into every
  name's 60-month distribution on an unhedged USD panel, and the lab has a standing finding that
  regional neutralisation is structurally unreachable here. The paper's international tests are
  **market-by-market with local factors**, which this panel cannot reproduce without a region
  label; building `TK` from **raw USD returns** and ranking globally is the implementable version
  and is a known departure from the source, not a neutral choice.
- *Long-only.* Only the low-`TK` leg is tradeable. The near-monotone decline of alphas across
  deciles is the favourable part of this: a top-quantile cut captures a graded relation rather
  than needing the spread. But note the lab's own 2026-09-01 finding that a **step at the top
  decile** makes a spline pointless and a quantile cut sufficient — here the paper's own figure
  shows a *gradient*, not a step, so the quantile depth is a real design choice.
- *What `TK` must NOT be fitted.* All four parameters come from laboratory experiments. Tuning
  `α`, `λ`, `γ`, `δ` on this panel would throw away the one property that makes the object cheap
  under the deflated-skill bar — that the construction is pinned by prior theory and contributes
  no search of its own. If a session wants a robustness variant, use the paper's own window
  variants, not its parameters.

**Known pitfalls.** The paper's own `t`-statistics are smaller than those of book-to-market or
IVOL; the authors argue the significance is impressive *given* the tied hands rather than large in
absolute terms. The within-decile co-movement means a low-`TK` book will be more concentrated in
risk than its name count suggests — relevant to the lab's concentration gate and to
`#573`'s correlation-matrix precondition if any decorrelation screen is run on it.

## Related

- `notes/2026-09-01-max-lottery-extreme-positive-returns.md` — the **nearest filed object**, and
  the tension is explicit. BCW's `MAX` is one extreme realisation in one month; `TK` is a
  functional of a 60-month distribution that BMW double-sort against `MAX` and find survives.
  **But `experiments/learnings.md` (2026-09-01) refutes the lottery limb on this panel by the
  lab's own measurement**: `MAX(5)` and `MIN(5)` carry the **same** sign and both **positive** —
  BCW's own criterion for "this is volatility, not lottery demand" — `spearman(MAX5, 21d vol) =
  +0.872`, and within trailing-volatility terciles `MAX(5)` is a clean null. Since BMW's
  component analysis puts the weight on **probability weighting**, i.e. the same tail-overweighting
  limb, that refutation is a direct prior against `TK` and must be stated in any hypothesis. The
  counter-argument is the U-shape in point 3 above: the lab's `MAX` null was established *within
  volatility terciles*, and `TK`'s extreme deciles are not separated by volatility, so the
  conditioning that killed `MAX` does not mechanically kill `TK`. That is a reason to run the
  free screen, not a reason to assume the result.
  Worth recording as a loose end: in the published multivariate Fama-MacBeth specification both
  `MAX` and `MIN` enter with **negative** signs, i.e. not the opposite-sign pattern BCW's
  univariate identifying test relies on. This is a multivariate specification with many controls
  and is not the same test, but it is the second source to put `MAX` and `MIN` on the same side.
- `notes/2026-09-20-salience-theory-choice-under-risk.md` and its two siblings — the **sibling
  theory**, filed, and that note's own closing line flagged that this folder "cites prospect
  theory's primitives without covering all of them". This note covers the limb it named.
- `notes/2026-09-19-capital-gains-overhang-reference-price.md`,
  `notes/2026-09-19-dynamic-reference-point-composite-cgo.md` — the reference-point family, and
  the note that records the lab's refutation of 52-week-high proximity.
- `notes/2026-12-06-prospect-theory-anomalies-and-the-three-characteristic-model.md` — the
  **forward-looking** companion by two of the same authors, which disagrees with this paper about
  reversal and whose inputs are not causal. Read it next; it is the reason not to treat "prospect
  theory" as one import.
- `notes/2026-12-05-investments-whose-histories-differ-in-length.md` and `#574` — the
  minimum-history precondition a 60-month window makes binding.
- `experiments/learnings.md`, 2026-09-01 — the reversal-in-costume screen and the `MAX`/`MIN`
  refutation, both of which this candidate must clear before it is written.
