---
title: "The co-exceedance COUNT as the comovement statistic — the one multi-market signed-comovement design that stays at the daily frequency, how it handles the session ordering (same-day in one direction, lagged in the other, chosen by which market closes first), and the fat-tailed null that absorbs most of the apparent excess"
authors: Bae, Karolyi, Stulz
year: 2003
venue: "Review of Financial Studies 16(3), 717–763 — Tier 1 (peer-reviewed, named in the rubric's top list). Full text read from the NBER working-paper version, w7913."
url: https://doi.org/10.1093/rfs/hhg012
citations: 892 (Crossref `is-referenced-by-count`, DOI:10.1093/rfs/hhg012, checked 2026-12-01). Semantic Scholar's DOI endpoint returns `not found` for this DOI (checked 2026-12-01) — the paper is indexed there under other ids; no count was taken from it rather than guessing. OpenAlex not consulted (budget reserved).
sample_period: "1995-12-31 to 1999-05-14 — 880 daily observations, i.e. slightly over three years. This is the single weakest axis of the paper and is stated as such below."
markets: "17 emerging markets via the IFC *investible* indices — 10 in Asia, 7 in Latin America — plus the S&P 500 for the US and the Datastream International Europe index for Europe. 19 series in all, four regions."
tier: "B, and the grade is set by the sample, not by the venue or the method. Tier-1 journal, authors with a long track record on international equity comovement, an explicit Monte Carlo calibration of its own null, several independent robustness axes (local-currency returns, Monday dummies, volatility-standardised thresholds, 2.5% instead of 5% tails, three-day windows, lagged conditioning), and the construction is fully specified. Against that: a 3.4-year sample, one crisis episode, emerging-market index returns rather than a cross-section of stocks, and no transaction costs anywhere (the paper is not about a trading rule, so that is not a gap). No replication of the specific statistic is known to this folder."
validation_overlap: false
published_post_2018: false
read: "Full text of NBER working paper 7913, `nber.org/system/files/working_papers/w7913/w7913.pdf`, HTTP 200 first request (421 KB). `pdftotext -layout` → 215.9 KB of text, 500 instances of ` the `. As `research/README.md` records for this file, the front matter and the cover page extract as control characters and spacing noise while the body is clean; the body was read from the start of section 1. Read in place: the introduction, section 2.1 (data and the session-ordering discussion), section 2.2 (the Monte Carlo calibration), section 3.1 (the multinomial-logit specification and the covariate list), section 3.2 (within-region), sections 4.1–4.3 (cross-region, the Monte Carlo for cross-region, and all the alternate specifications), the conclusion, and the table legends for Tables 7 and 8. `file` reports '7 page(s)', which is wrong again — the 2026-10-07 page-count lesson."
anti_lookahead_note: "The paper's whole empirical content is dated: its sample is one named crisis window and its narrative is about specific episodes. NONE of that is recorded here. What is recorded is (a) the statistic's construction, (b) the session-ordering rule, (c) the shape of the null-calibration result and the direction in which it cuts, and (d) the pattern of which robustness axes the cross-region result survives. No count of co-exceedances, no date, no country-specific claim and no event is carried over. The sample ends in May 1999 and cannot touch the lab's 2018–2023 validation split. Nothing in this note is post-2023."
access_note: "`nber.org/system/files/working_papers/w<n>/w<n>.pdf` confirmed working, first request, as `research/README.md` already records. Two NEW access facts from the same session, both recorded in tonight's coverage row: `repec.cepr.org/repec/cpr/ceprdp/Dp<n>.pdf` returns **HTTP 403 with a 4,544-byte HTML body** (CEPR discussion-paper PDFs are closed to an automated client), and `hec.fr/var/fre/storage/original/application/<hash>.pdf` returns **HTTP 200 with the 248 KB HEC Paris French homepage** — an eleventh 'looks like an answer' mode, and the RePEc `ebslgwp.hhs.se/scripts/redir.pl` wrapper passes straight through to the same shell."
---

## Why this source was admitted

The [2026-11-30] aim asked for a **multi-market treatment of a sign-conditioned comovement
statistic**, admissible only if it (i) conditions on the sign or tail of *both* legs, (ii) covers
more than three national markets, (iii) states whether the asymmetry survives temporal aggregation
or a non-synchronicity control, and (iv) needs nothing but daily closes.

This paper is the **only one of tonight's three** that meets all four, and in particular it is the
only one that meets (iii) *without retreating to a longer horizon*. It stays at the daily
frequency and solves the session problem by **ordering the lag by which market closes first**. The
other two sources admitted tonight — `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md`
and `2026-12-01-dynamic-asymmetric-copula-threshold-correlations.md` — both state in as many words
that they moved to weekly returns *in order to* avoid non-synchronicity. That is the answer to the
hard clause of the aim, and it is given in the coverage row and in `SUMMARY.md` rather than left
implicit.

## Mechanism

The paper's target is not a return premium. It is a **measurement claim about the shape of
cross-market dependence**, and the mechanism it proposes is that dependence in the tails is not the
same object as dependence in the body.

The argument, stated in the introduction, runs: a correlation assumes a **linear propagation
mechanism**, in which comovement is proportional to the size of the shock. But the phenomena people
have in mind when they speak of markets falling together are not linear — they are thresholded
("something different about extremely bad events"), so a large shock may propagate where a small one
does not. A correlation gives equal weight to small and large moves and therefore *hides* a
threshold effect behind "the large number of days when little of importance happens."

So: replace the correlation with a **count of joint tail events**. Do not compute a correlation
*of* large returns (that would be dominated by a handful of observations); count how many markets
are simultaneously in the tail. The economic reading of the count is epidemiological — given that
N units are already infected, how likely is it that K more become infected — and the authors import
the multinomial logistic regression from that literature for exactly that reason.

Two structural facts fall out of this framing and both are more transferable than the paper's
estimates.

1. **Conditioning on a large move mechanically raises measured correlation when a common factor is
   present**, because a large return is more likely to come with a large realization of the common
   factor. So "correlations were higher in the turbulent sub-period" is not evidence of anything by
   itself — this is the Boyer–Gibson–Loretan / Forbes–Rigobón point, and it is the same conditioning
   bias already filed in `2026-11-30-exceedance-correlation-and-the-conditioning-bias.md`. The
   paper's response is not to correct the bias analytically but to **build the null by simulation**
   (next section).
2. **A count is invariant to the scale of the tail returns.** That is why it survives where a
   conditional correlation does not, and it is also why it throws away magnitude information.

## Construction recipe

Everything here runs on daily closes, which is why the source is admissible at all. Four steps.

**1. Define an exceedance.** For each series, mark day *t* as a negative exceedance if the return
is in the bottom 5% of that series' own return distribution over the sample, and a positive
exceedance if it is in the top 5%. Positive and negative tails are treated as **separate
variables** throughout — the model is estimated twice, once per tail, and the paper tests that
separation rather than assuming it.

Two alternative threshold definitions are used and both matter for an implementation here:

- **2.5% instead of 5%.** Fewer events, same qualitative pattern.
- **Volatility-standardised thresholds**: a positive extreme is a return above `+1.65 × h_t` and a
  negative extreme one below `−1.65 × h_t`, where `h_t` is conditional volatility from an
  EGARCH(1,1) fit to the regional index. Under this definition the probability of an exceedance is
  (approximately) constant through time by construction. **This is the definition to use.** With
  unconditional sample-quantile thresholds, exceedances cluster in high-volatility periods *by
  arithmetic*, so "own-region volatility predicts own-region exceedances" is guaranteed and
  uninformative; the paper reports that under the standardised definition that effect disappears
  while the cross-region effect does not.

**2. Form the co-exceedance count.** For each region and each day, count how many of the region's
markets are in the same tail. Collapse the count into an ordered polychotomous variable with five
categories — 0, 1, 2, 3, and 4-or-more — because each extra covariate costs *m−1 = 4* extra
parameters and the model has to stay parsimonious.

**3. Model the count with a multinomial logit.**

    P_i = exp(β_i' x) / [1 + Σ_{j=1..m-1} exp(β_j' x)],    P_0 = 1 / [1 + Σ_j exp(β_j' x)]

estimated by maximum likelihood (BFGS), with goodness of fit as McFadden's pseudo-R² and
significance from the information matrix. Two reporting devices beyond the coefficients, both worth
copying:

- the **marginal change in each category's probability** per unit change in a covariate, evaluated
  at the covariates' unconditional means (Greene ch. 19), because a logit coefficient's sign does
  not pin down the sign of the probability change for every category — the paper hits exactly that
  case and attributes it to the nonlinear logistic map;
- the **co-exceedance response curve**: the five category probabilities plotted across the whole
  observed range of a covariate rather than at its mean, because the derivative at the mean misses
  the nonlinearity. The authors name this as their own device and credit an epidemiology paper for
  it.

**4. Covariates, and the session rule — the part the aim was asking about.**

Own-region covariates: the conditional volatility of the regional index at *t* (`h_t`, EGARCH(1,1)
on the IFC investible regional index), the lagged regional average exchange-rate change against the
dollar (`e_{t−1}`), and the lagged regional average short interest rate (`i_{t−1}`).

Cross-region covariates: the **other** region's co-exceedance count `Y*_j` and its conditional
volatility `h*_j`.

The timing of those two cross-region covariates is set **per direction, by the close ordering**:

> "On a given day, trading starts in Asia and ends in the Americas. Consequently, information that
> becomes available in Latin America at noon cannot affect stock prices in Asia the same day."

So:

- **Asia ← Latin America / US / Europe**: use the other region's values at **t − 1**. ("For the
  contagion test from Latin, US, and Europe to Asia, lagged `h*_j` and `Y*_j` are used to adjust for
  the nonsynchronous trading.")
- **Latin America ← Asia**: use **same-day** values, "Remember that Asia closes before the markets
  in Latin America open on the same day; as a result, we use same day returns in measuring contagion
  from Asia to Latin America."

For the US and Europe the count is a single series, so the multinomial collapses to a **binomial**
logit; everything else — inference, pseudo-R², response curves — is computed identically.

**5. Build the null by simulation, not from a formula.** Take the sample covariance matrix, assume
it is stationary over the sample, and draw 880 returns × 5,000 replications from a multivariate
distribution with that covariance. Re-run the *same* non-parametric exceedance count on each
replication. Report the simulated mean, standard deviation, 5% and 95% quantiles, and a simulated
p-value for the observed count. The distribution drawn from is a multivariate Student-*t* with
`N + K − 1` degrees of freedom, with `K` swept from 1 (heavy co-kurtosis) to 25 (approximately
multivariate Normal) — i.e. **the null's tail thickness is a swept parameter rather than an
assumption**.

## Robustness evidence (qualitative only)

**The null-calibration result is the single most transferable finding in the paper, and it is a
caution rather than a discovery.** Against the approximately-Normal null (`K = 25`), the observed
number of deep co-exceedances is extreme in both regions. Against the heavy-co-kurtosis nulls
(`K = 1` to `10`), the Asian counts are **entirely ordinary** — the simulated distributions produce
the observed counts in a large fraction of replications. Latin America is the harder case: the
paper reports that even the moderate and heavy-tailed nulls cannot reproduce the deepest negative
co-exceedances there, while the *positive* tail counts are unremarkable under those same nulls, and
it is that **asymmetry between tails under a fat-tailed null** — not the raw count — that it treats
as the challenge to a linear model.

The authors themselves flag the obvious objection to leaning on the heaviest null: the `K = 1`
scenario implies marginal kurtosis far above what the actual return series exhibit. So the honest
reading is: *the co-exceedance excess over a Gaussian null is large and mostly uninformative; the
excess over a plausibly fat-tailed null is small, direction-dependent, and the real result.*

What survives which axis:

- **Local-currency instead of dollar returns** — unchanged.
- **Monday dummies** — insignificant.
- **Volatility-standardised (±1.65 h_t) thresholds** — own-region volatility stops predicting
  own-region counts (as it should), and the **cross-region co-exceedance count still predicts**.
  Interest rates stop being useful under this definition; exchange-rate changes remain.
- **2.5% instead of 5% tails** — similar pattern, fewer events.
- **Three-day windows instead of one day** (a co-exceedance is any two markets in the tail within a
  moving three-day window) — "similar" for Asia, **weaker for Latin America**. This is the paper's
  own temporal-aggregation check and it cuts against aggregation, which is relevant to `#547`.
- **All covariates lagged one day** (a genuine out-of-sample-in-timing specification, though still
  in-sample estimation) — pseudo-R² falls, but the significance of yesterday's cross-region
  co-exceedance count is "not less than" that of the same-day count.
- **A US-exceedance dummy added**, to test whether the cross-region count is just a proxy for a US
  tail event — results unchanged.

Two sign-pattern findings, recorded as patterns and not as numbers. **Direction matters and it is
not symmetric**: emerging-region tail counts carry information for each other and for Europe, while
Asian tail events are reported as having no effect on the US. And the paper's own asymmetry result
is **region-specific, not universal** — the Asian co-exceedance distribution is described as
"mostly symmetric" between tails, while Latin America shows the negative-tail excess. A
sign-conditioned comovement asymmetry is therefore not a property of equity markets in general in
this evidence; it is a property of *some* groups of markets.

## Implementability here

**What is directly computable on this lab's panel, with no new data.** Nine large-cap national
indices' worth of constituents, USD-converted daily closes, the `eligible` panel. Every ingredient
above except the EGARCH fit is a rolling quantile and a row-wise count; the EGARCH can be replaced
by any causal volatility estimator the folder already holds (an EWMA, or a range-based estimator
from `2026-08-29-range-based-volatility-estimators.md`) without touching the logic, since all the
threshold needs is a conditional scale.

**The session rule is the part to carry, and it is free.** Build a per-region *close-ordering*
table once — Asia closes, then Europe, then the US, on the same calendar date — and for each
ordered pair (source region → target region) decide same-day or `t−1` *by that table*, not by
convenience. This is the operational form of `#550`(a): a lagged cross-region correlation is
guaranteed positive by timestamp arithmetic, so the question is never "is there a lead-lag" but
"is there one **beyond** what the close ordering forces". The paper's own design answers that
question by construction, because in the direction where the session ordering already permits
same-day transmission it *uses* the same day, and in the direction where it does not, it uses the
lag. Under protocol v3, where a row emitted on date *d* fills at each name's next real close, both
variants are causal.

**A concrete, cheap, pre-trial measurement this unlocks** — and it belongs in the owed-measurement
set rather than in a candidate file. Define a region-level daily tail event as "region *r*'s
eligible-member equal-weight return is below `−1.65 × σ̂_{r,t}`", with `σ̂` a causal EWMA. Count,
per day and per region, how many of the lab's nine national groups are in the tail. Then ask the
two questions that decide whether anything downstream is worth a trial:

1. **Is the count's cross-region predictive content anything other than the close ordering?** Fit
   the ordered logit above with the session-ordered lag, and refit it with the *wrong* lag
   (same-day where the ordering forbids it). If the apparent predictability does not survive the
   correctly-ordered specification, there is nothing here. This is the direct analogue of `#494`'s
   conditioning screen and it should be run with it.
2. **Does the count beat a fat-tailed null, not just a Gaussian one?** Re-run the count on
   simulated panels drawn from the sample covariance with multivariate-*t* innovations, sweeping the
   degrees of freedom, exactly as the paper does. **The lab's existing random-selection null is a
   relabelling null, not a distributional one**, so it does not answer this question; and the
   2026-10-08 lesson ("beating the null is not beating the pool") applies here in a second form —
   beating a *Gaussian* null is not beating a *fat-tailed* one. Pre-register the degrees of freedom
   sweep before looking at the result.

**Three reasons to expect a trial built on this to fail, stated before anyone writes one.**

- **It is a timing signal in a family the lab has already priced as mostly unreachable.** A
  cross-region tail-count signal naturally produces a de-risking or rotation overlay, and under v3
  the benchmark pool is fully invested while Sharpe is on excess returns, so any construction that
  sits in cash forfeits the equity premium (the 2026-10-09/10 structural finding). The only shape
  worth writing is a **fully-invested cross-sectional tilt** — e.g. tilt *within* the eligible panel
  toward regions whose tail count is low — never a cash-raising rule.
- **Tail events are rare by construction.** At a 5% threshold, deep co-exceedances are a handful of
  days per decade on nine regions. The lab's own 2026-10-09/10 band finding has the matching
  warning: a near-static book's monthly observations are one draw repeated, and its *t*-statistics
  are upper bounds. A signal that fires on tens of days cannot support the gate's error bars, and
  the minimum-detectable-skill arithmetic already filed (`#473`'s cluster) is the right screen to
  run *before* writing it.
- **The source's own sample is 3.4 years and one episode.** Its magnitudes must not be imported in
  any form — `#517` applies unchanged.

**What is NOT implementable.** The paper's exchange-rate and interest-rate covariates (no macro
data in `data/store/`), and the IFC investible-index construction (the lab's panel is nine
large-cap national indices, so the emerging-market localisation of the paper's strongest result —
Latin America — is **excluded by construction**, which per the README makes a null on it
uninformative rather than evidence against it).

## Related

- `2026-11-30-exceedance-correlation-and-the-conditioning-bias.md` — Ang–Chen. The single-market,
  sign-conditioned-on-both-legs source this one is the multi-market counterpart of. Ang–Chen
  supplies the statistic (exceedance correlation) and the conditioning-bias correction; this paper
  refuses the correlation entirely and counts instead. Read the two together: the aim's criteria
  (i)–(iii) are met by Ang–Chen on one market and by this paper on seventeen.
- `2026-11-30-synchronizing-daily-closes-across-time-zones.md` and
  `2026-11-30-stale-closes-and-the-one-beta-fair-value-correction.md` — the *unconditional*
  correction literature. This paper's session rule is the **design-side** alternative to correcting
  the statistic: rather than de-staling the returns, choose the lag so that the regression is causal
  in every time zone. Cheaper, and it needs no fitted `β`.
- `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` and
  `2026-12-01-dynamic-asymmetric-copula-threshold-correlations.md` — tonight's other two, both of
  which retreat to weekly returns to avoid the problem this one solves by lagging.
- `2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` —
  Embrechts–McNeil–Straumann. The theory behind why a count and a correlation are different objects
  in the tail, and why the Gaussian null in step 5 above is the weak one.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the multi-market
  **refutation** on the parent object. The pairing to hold in mind: the sign-conditioned *second
  moment* does not carry a cross-sectional premium outside the US, while the sign-conditioned
  *count* carries cross-region information. Those are consistent, and neither licenses the other.
- `experiments/learnings.md`, Protocol v3 section, 2026-10-09/10 — the two structural facts about
  the v3 gates (cash forfeits the equity premium; a relabelling null is not a distributional null)
  that between them rule out most of the obvious candidates this note could motivate.
