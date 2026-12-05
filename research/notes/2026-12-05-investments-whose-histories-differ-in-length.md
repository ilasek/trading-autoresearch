---
title: "Analyzing Investments Whose Histories Differ in Length" — read for the combined-sample estimator, the sign reversal it can cause in a cross-sectional ranking, and the one identifying assumption this lab's panel violates by construction
authors: Stambaugh
year: 1997
venue: Journal of Financial Economics 45(3), 285–331 (venue tier 1). Read in full from the NBER working-paper version (w5918, February 1997) deposited at UPenn ScholarlyCommons; section, equation and table numbers below are the WORKING PAPER's
url: https://doi.org/10.1016/S0304-405X(97)00020-2 — body read at https://repository.upenn.edu/server/api/core/bitstreams/664e0370-b1de-4dab-9ddc-b2b30ccc28c7/content (2.1 MB, 52 pages; `pdftotext -layout` → 138 KB of text, 1,003 instances of `" the "`, `( )`-dropout check zero)
citations: 205 (Semantic Scholar, checked 2026-12-05); 154 (Crossref `is-referenced-by-count`, checked 2026-12-05)
sample_period: monthly 1/1970–12/1995 (example 1: USA and EAFE from 1/1970, IFC emerging composite from 1/1985); example 2: 22 IFC "investable" country indices ending 12/1995 with histories of 26–84 months and starting dates 1/1989–11/1993. No part of the sample touches 2018–2023
markets: US equity index, EAFE, IFC emerging-market composite, 22 individual emerging markets; USD excess returns throughout
tier: A
validation_overlap: false
published_post_2018: false
---

## Mechanism

This is not a signal. It is the estimation problem **this lab's panel creates by
construction and has never addressed**: under protocol v2 a column appears in `prices`
only once its name has been eligible, so on any rebalance date the eligible names have
wildly unequal history lengths. Every candidate with a formation window must then either
truncate to the names with full history or compute on fewer observations. The paper's
result is that **both of those are wrong, and the first is the worse of the two**.

The economic content is one sentence: *a long-history asset's extra observations carry
information about the moments of a short-history asset's returns*, and the channel is the
correlation between them. If an asset with a full history earned more over the recent
overlapping window than over its whole history, then its recent sample mean is too high
relative to its own more precise estimate; and if a short-history asset is positively
correlated with it, that short-history asset's recent sample mean is **also** too high, by
the regression slope times the long asset's own discrepancy. The same argument runs on
second moments: a long asset whose recent variance exceeded its full-sample variance
implies a short asset whose recent variance and covariance are too high in absolute value.
The author's own framing of the conclusion: *"it is neither necessary nor desirable to
truncate the sample so that the lengths of all return series are determined by the length
of the shortest series."*

The statistical parent is Anderson (1957); the factorisation is to write the joint density
of the long and short panels as `p(Y₁)·p(Y₂|Y₁)`, which makes the MLE analytic.

## Construction recipe

Two start dates, `N₁` long-history assets observed for `t = 1…T` and `N₂` short-history
assets observed for `t = s…T`, with `S = T − s + 1` the overlap and `S > max(N₁, N₂+2)`.
Returns are i.i.d. multivariate normal. On the **truncated (overlap) sample only**,
regress the short assets on the long assets to get intercept `â`, slope `B̂` (`N₂ × N₁`)
and residual covariance `Σ̂ = (Y₂,S − XĈ)'(Y₂,S − XĈ)/S`. Then (the paper's
Proposition 1, equations 16–20):

- `Ê₁ = (1/T) Σ_{t=1..T} R₁,t`   — the long assets' mean on the **full** sample
- `Ê₂ = Ê₂,S + B̂(Ê₁ − Ê₁,S)`   — the short assets' mean, **corrected**
- `V̂₁₁ = (1/T) Σ_{t=1..T} (R₁,t − Ê₁)(R₁,t − Ê₁)'`
- `V̂₂₁ = B̂ V̂₁₁`
- `V̂₂₂ = Σ̂ + B̂ V̂₁₁ B̂'`

Everything on the right-hand side is computable from data at or before the estimation
date, so the whole estimator is causal under v3's next-real-close fill rule.

**Four properties of this recipe that matter more than the algebra.**

1. **It can reverse a ranking.** The adjustment is `B̂(Ê₁,S − Ê₁)` in the downward
   direction, and the paper states outright that `Ê₂ − Ê₁` can carry a different sign from
   `Ê₂,S − Ê₁,S` — specifically whenever `B̂ > 1`. A lab that ranks a cross-section and
   holds a band is exposed to this directly: the correction is not a shrinkage toward the
   middle, it is an affine map that can cross names over each other.
2. **The combined-sample MLE of `V` is positive definite whenever `V̂₁₁` and `Σ̂` are, and
   the obvious alternatives are not.** The paper's equations (21) and (22) are the
   "paste the full-sample block into the truncated-sample matrix" estimator and its
   correlation analogue, and the text says each *"need not be positive definite"*. This is
   the bridge to the nearest-correlation-matrix note filed alongside this one.
3. **The correlation moves in a signed, predictable way.** If the long asset's overlap
   variance exceeds its full-sample variance, the combined-sample correlation estimate is
   **smaller in absolute value** than the truncated-sample one (the paper's 32–34).
4. **There is a GMM reading, and it names the over-identification.** `Ê` is also the GMM
   estimator on moment conditions in which the pre-`s` observations of the long assets
   enter as `N₁` **over-identifying** restrictions, with a block-diagonal weighting matrix
   whose zero off-diagonal blocks encode temporal independence. That is the hinge the
   companion GMM note turns.

**Multiple start dates (section 4).** Generalises to `J` start dates with assets ordered
`S₁ > S₂ > … > S_J`, which is the realistic case. **The closed form requires the covered
periods to form NESTED subsets** — Little and Rubin's "monotone data". The concluding
remarks are explicit that when nesting fails, *"such as when one series has both an early
starting date and an early ending date"*, the moments must be obtained numerically by
data augmentation — EM for the MLE, Gibbs for the Bayesian predictive density.

**Estimation risk.** Portfolio opportunities are characterised by a Bayesian predictive
distribution under a diffuse prior; an informative natural-conjugate prior is equivalent to
appending `T₀` hypothetical equal-length observations, after which `Ê₁` becomes a weighted
average of sample and prior means with weights `T/(T+T₀)` and `T₀/(T+T₀)`, and `Ê_S` the
same with `S/(S+T₀)`.

## Robustness evidence (qualitative only)

- **Repeated-sample (frequentist-risk) experiment, 5,000 draws**, moments calibrated to the
  combined-sample estimates of the paper's own three-asset example, relative risk aversion
  3. The **ordering** is what transfers: combined-sample Bayesian best, combined-sample MLE
  essentially tied with it, both truncated-sample methods clearly worse. The paper's own
  summary of the ordering is the useful part — *"ignoring estimation risk in this example is
  not as costly as truncating the sample."* The certainty-equivalent loss magnitudes
  (single-digit versus mid-teens basis points per month, depending on the comparison) are
  properties of that calibration and **must not be carried anywhere**, by the folder's own
  standing rule against importing simulation levels as expectations.
- The analytic results are theorems with a published proof route (Anderson 1957 plus the
  paper's appendix), so they do not depend on replication for their validity. The method's
  practitioner uptake is documented inside the paper (a footnote records a Goldman Sachs
  Asset Management group applying it).
- **Not robust to, and the paper says so:** survival. *"The inclusion of any asset in the
  sample is, by construction, conditioned on the survival of that asset through period T"*,
  the methods *"do not incorporate survival probabilities"*, and relying on the conditional
  distribution *"could be unwise, especially if that probability is substantial."*

## Implementability here

**The object maps onto this repo almost exactly, and the panel breaks the key assumption.**

- **The identifying assumption, and the specific way this lab violates it.** The start date
  `s` may be stochastic and even endogenous, *provided* it does not depend on realisations
  of the short-history asset's returns **prior to** `s` — returns not in the sample. The
  paper names a real violation: Goetzmann and Jorion (1996) argue the IFC's decision to add
  a country to its emerging-markets list depends on that country's previous returns. **This
  lab's `eligible` panel is point-in-time index membership, and admission to a large-cap
  national index depends on the candidate name's own prior price, size and liquidity
  history.** So the panel is in the violating case, in the documented form. The correction
  is therefore **not guaranteed unbiased here**, and that is the source's own limitation
  rather than an objection invented in this note. The honest use is as a *construction* and
  a *diagnostic*, not as a bias fix with a warranty.
- **The nesting requirement fails too, and for a second independent reason.** Names leave
  this panel (lost eligibility, delisting — v3 charges a 30% loss on a held series that
  ends), so a column can have both a late start and an early end. That is precisely the
  non-monotone case the concluding remarks exclude from the closed form. The reachable
  options are the companion GMM paper's multi-interval extension, or EM / Gibbs, or
  restricting the estimator to a sub-panel that *is* nested on the estimation window.
- **Costs.** The estimator changes which names are ranked where; it does not itself trade.
  Under v3 the turnover it induces relative to a truncating candidate is the thing that has
  to be paid for, and nothing in this paper prices it.
- **Three free measurements it licenses**, all on train/validation only, all without a
  trial: (a) on a typical validation rebalance date, how many eligible names a 252-day and
  a 63-day minimum-history screen drops, and whether the dropped set's realised forward
  return differs from the kept set's; (b) for a candidate that ranks a cross-section, how
  many names change band membership once `Ê₂ = Ê₂,S + B̂(Ê₁ − Ê₁,S)` is applied with the
  long-history names as `R₁`; (c) the distribution of `B̂` across short-history names, since
  the sign-reversal result binds only where `B̂ > 1`.
- **Known pitfalls.** The i.i.d. multivariate-normal assumption is strong for daily equity
  returns and the paper flags conditional-moment variation as unaddressed. `B̂` must be
  estimated on the overlap only, which is short exactly for the names the correction is for,
  so `B̂` is noisiest where it matters most and `N₂ + 2 < S` can bind at panel width. And
  the method's natural scale is a handful of assets or sleeves, not 1,400 names: `B̂` is
  `N₂ × N₁`, so a full-panel application is a large multivariate regression whose own
  estimation error the paper does not price.

## Related

- `notes/2026-12-05-gmm-with-unequal-length-samples.md` — the same adjustment without the
  i.i.d.-normal assumption, extended to arbitrary moment conditions and to series that
  differ at **both** ends; it is the route around the nesting failure above.
- `notes/2026-12-05-nearest-correlation-matrix-from-pairwise-complete-data.md` — the repair
  for the indefinite matrices this paper's equations (21)–(22) warn about.
- `notes/2026-09-13-listing-age-as-a-level-effect.md` — why the set a minimum-history screen
  drops is **not** return-neutral, which is what makes measurement (a) above worth running.
- `notes/2026-11-18-the-unbalanced-panel-formula-and-when-not-to-use-it.md` — a different
  object on the same panel shape: that note is about the **standard error** of a pooled
  statistic, this one is about the **point estimates** of moments. Neither substitutes for
  the other.
- `notes/2026-09-30-bayes-stein-shrinking-an-estimated-mean-vector.md` and
  `notes/2026-09-30-optimal-shrinkage-of-a-high-dimensional-mean-vector.md` — distinct
  mechanism: those shrink every mean toward a **common target** to reduce estimation error;
  this transfers information **across assets with unequal sample sizes** and can move an
  estimate away from the cross-sectional centre.
