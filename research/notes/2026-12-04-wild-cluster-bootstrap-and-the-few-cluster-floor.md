---
title: "Bootstrap-Based Improvements for Inference with Clustered Errors"
authors: Cameron, Gelbach, Miller
year: 2008
venue: The Review of Economics and Statistics 90(3), 414–427 (venue tier 1)
url: https://doi.org/10.1162/rest.90.3.414 — read in full from NBER Technical Working Paper 344 (September 2007), https://www.nber.org/papers/t0344.pdf (HTTP 200, 379 KB, 64 pages; `pdftotext -layout` → 101 KB of text, 390 lines containing `" the "`, `( )`-dropout check zero, no ASCII shift, title line read before parsing and verified)
citations: 4311 (Crossref `is-referenced-by-count`, checked 2026-12-04)
sample_period: Monte Carlo throughout (1,000 replications per design; 250 with 199 bootstrap replications for the individual-level re-analysis), plus two pre-2000 US policy-evaluation illustrations — a 50-state × 21-year aggregated CPS panel and an 8-year March-CPS aggregate around a 1986 tax reform. No part of the sample touches 2018–2023; there is no financial data in the paper
markets: none traded
tier: A
validation_overlap: false
published_post_2018: false
---

## Access

First-request fetch from NBER, which `research/README.md` records as a reliable channel. The
NBER version carries the © notice limiting verbatim quotation to two paragraphs; the quotations
below are single clauses. The published REStat version was not attempted.

## Mechanism

This is the **grouped-resampling** half of tonight's object, and the question it answers is the
one the folder's [2026-11-17] cluster left priced but unrepaired: *the cluster-robust variance
estimator's asymptotic justification is in the number of clusters `G`, and at small `G` it
over-rejects — so what do you do instead?*

**The problem, stated as the paper states it.** The cluster-robust variance estimator (CRVE;
White 1984, Arellano 1987, Liang–Zeger 1986) permits heteroskedasticity and arbitrary
within-cluster correlation, but *"the asymptotic justification assumes that the number of
clusters goes to infinity"*. With 5–30 clusters, a nominal-5% Wald test using CRVE and normal
critical values rejects materially too often. The paper's own framing of the practical error is
worth carrying: for fixed-effects panels *"the errors are usually correlated even after control
for fixed effects, yet many studies either provide no control for serial correlation or
erroneously cluster at too fine a level"*.

**The distinction that does all the work: bootstrap-*t* versus bootstrap-*se*.** A bootstrap
whose resamples are used only to compute a standard error, which is then fed to a normal
critical value, is a *bootstrap-se* procedure. A bootstrap that resamples the **studentized
Wald statistic itself** and reads critical values off the resampled distribution is a
*bootstrap-t* (percentile-t) procedure. The true size of a test is `α + O(G^{−j/2})`; a
bootstrap provides **asymptotic refinement** — a larger `j`, hence faster convergence to
nominal size — only when it is applied to an **asymptotically pivotal** statistic, which the
Wald statistic is and the coefficient is not. Therefore:

> **bootstrap-t refines; bootstrap-se does not.** This is a theorem-level distinction, not a
> preference, and the paper shows it matters in practice.

A third family, bias-corrected-accelerated (BCA) intervals — *"STATA reports BCA rather than
percentile-t confidence intervals"* — bootstraps the non-pivotal coefficient and then corrects
for bias and skewness. It *should* refine; in the paper's simulations it **does not**, giving
rejection rates no better than raw CRVE. That is a concrete, citable warning against the
default output of a standard tool.

**Four resampling schemes, and which may be used when.**

- **Pairs cluster**: resample whole clusters `(y_g, X_g)` with replacement. Cannot impose a
  null, so it is centred on `β̂`. Its failure mode is specific and sharp: when a regressor is
  **invariant within cluster** (a policy dummy, a region label, a market label), some resamples
  draw clusters with the regressor taking only one value, and the coefficient is then
  **inestimable**. The paper finds this binding at `G ≤ 10` in its application.
- **Residual cluster**: resample the cluster error *vectors*. Assumes the `u_g` are i.i.d.
  across clusters — so it **rules out heteroskedasticity across clusters** — and presumes a
  balanced panel.
- **Wild cluster**: multiply each cluster's residual vector by a scalar drawn independently per
  cluster. Relaxes both of the residual bootstrap's restrictions, and **does not resample the
  regressors**, so the pairs-cluster inestimability problem *"does not arise"*.
- **The BDM bootstrap** (Bertrand–Duflo–Mullainathan's own procedure) uses default standard
  errors inside a bootstrap-t; better than no bootstrap, not better than the wild cluster
  version.

**The recommendation.** *"We find that an alternative cluster bootstrap, the wild cluster
bootstrap does especially well. … The variation we use is one that uses equal weights and
probability, and uses residuals from OLS estimation that imposes the null hypothesis."* Two
ingredients, both load-bearing: **Rademacher weights** (`±1` with probability ½ each) and
**imposing `H₀`** when the object is a test, following Davidson–MacKinnon (1999).

## Construction recipe

**Wild cluster bootstrap-t with `H₀` imposed**, for `H₀: β₁ = β₁⁰`:

1. Estimate the model on the full sample and compute the Wald/`t` statistic
   `w = (β̂₁ − β₁⁰)/s_{β̂₁}` with the **cluster-robust** standard error.
2. Estimate the **restricted** model that imposes `H₀`, giving `β̃^R` and restricted residuals
   `û^R_g` for each cluster `g = 1, …, G`.
3. For each of `B` replications: draw `a_g ∈ {−1, +1}` with probability ½ each,
   **independently per cluster** (one draw for the whole cluster, not per observation); set
   `û^{R*}_g = a_g û^R_g`; form `ŷ*_g = X'_g β̃^R + û^{R*}_g`, keeping `X_g` **unchanged**.
4. Re-estimate on the pseudo-sample and compute `w* = (β̂*₁ − β₁⁰)/s_{β̂*₁}` with the standard
   error computed the **same way as in step 1**. Because the resampling DGP has `β₁ = β₁⁰`, the
   centring is on `β₁⁰`, not on `β̂₁`.
5. Reject at level `α` iff `w` falls outside the `[α/2, 1 − α/2]` quantiles of `{w*_b}`.

**Parameters and variants.**

- **`B ≥ 999`** is the paper's recommendation; its own BDM re-analysis used 199 only to keep the
  Monte Carlo tractable and says so.
- **Rademacher weights refine when the estimator is symmetrically distributed.** If it is
  asymmetric, use **Mammen (1993)** weights — `a_g = (1 − √5)/2 ≈ −0.6180` with probability
  `(1 + √5)/(2√5) ≈ 0.7236`, else `1 − (1 − √5)/2` — which are *"the only two-point distribution"*
  satisfying `E[a] = 0, E[a²] = 1, E[a³] = 1`. Davidson–Flachaire (2001) nonetheless support
  Rademacher even in the asymmetric case.
- **The hard floor on resolution.** With few clusters the number of distinct wild-cluster
  pseudo-samples is finite (`2^G` for Rademacher), so the bootstrap distribution is not smooth
  however large `B` is. At `G = 5` that is 32 points; no amount of computation repairs it. This
  is the structural reason very small `G` cannot be rescued, only improved.
- **For a confidence interval rather than a test**, the null cannot be imposed; centre on `β̂₁`
  and accept that the pairs-cluster failure mode returns if any regressor is within-cluster
  invariant.

## Robustness evidence (qualitative only)

Simulation plus two policy-evaluation re-analyses; no replication literature is reviewed, but
the paper's own object — a known-DGP rejection rate — is the thing that would be replicated,
and the citation count is Tier-1-scale.

1. **Ignoring clustering is catastrophic, not marginal.** With within-cluster correlation in
   both regressor and error, default i.i.d. standard errors give rejection rates around
   **0.43–0.50** for a nominal-5% test. This is the paper's demonstration that the correction is
   needed at all, and it is an order-of-magnitude statement rather than a refinement.
2. **CRVE with normal critical values is much better and still over-rejects**, at small `G`,
   by roughly the amount one would get from using a normal critical value when the statistic is
   actually `t` with `G − 2` degrees of freedom. The `CR3` finite-sample correction closes most
   but not all of the gap.
3. **Every bootstrap-t method improves on CRVE-with-normal; the residual and wild cluster
   bootstrap-t rejection rates are statistically indistinguishable from nominal**, with the
   residual version the exception at the very smallest `G`. The pairs cluster bootstrap-t lands
   near 0.08 — better than CRVE, significantly above nominal.
4. **BCA with pairs-cluster resampling provides no improvement on CRVE** despite being
   theoretically refined, and the wild cluster **bootstrap-se** under-rejects at `G ≤ 10`.
   Both are cautions against the bootstrap-se / interval-method shortcuts.
5. **In the re-analysis of the most-cited few-cluster cautionary study, the wild cluster
   bootstrap-t attains close-to-nominal size with as few as six clusters**, and the authors
   state there is *"no noticeable loss of power after accounting for size"*. **This is the
   source's answer to admission criterion (iii): the size repair is not bought with power.**
   Power rises with `G`, as expected, *"since there is then greater precision in estimation"*.
6. **Under heteroskedastic clustered errors** the Moulton-type correction and the residual
   bootstrap lose their theoretical justification; the wild cluster version does not, which is
   the reason it is the recommendation rather than the residual version.
7. **Honest about its own limits**: the pairs-cluster inestimability problem is found and
   reported in the authors' own applications rather than buried, and one disagreement with the
   earlier literature's reported rejection rates is flagged as unexplained
   (*"for reasons we cannot explain"*).

## Implementability here

**What this is for, and what it is not.** It is **not** the instrument for the lab's main
pooled-panel claim: the natural clusters there are the **date** (1,562 daily dates on
validation) or the **name** (~1,000 eligible), and at those counts `G → ∞` asymptotics are
fine and the first note tonight's `√T`-rate discount is the live issue instead. This source
becomes the right instrument precisely when the lab clusters at a **coarse** level, and it has
several:

- **Region or listing market.** `experiments/learnings.md`'s measured win
  `lv_illiq_region_relative` is a **region demean**, and `#560`(a)'s within-market conditioning
  operator groups by listing market. Protocol v2's panel is **nine tracked indices**; the lab's
  region labels are of order 15. **That is `G ≈ 9–15`, squarely inside this paper's
  few-cluster range**, and any `t` on a region- or market-level contrast computed with normal
  critical values is over-rejecting by the amount in finding 2.
- **Month or year, when the claim is about the time axis.** ~72 validation months is fine;
  **six validation years is not**, and a "the effect is present in each year" style statement
  clustered on year has `G = 6`.
- **Sector / industry group.** The lab has run 8–10 group constructions (the ETF lead-lag
  screen used 8 groups).

**Concrete adaptation.**

- **Any contrast whose dependence is charged at the region, market, sector or year level should
  be tested with the wild cluster bootstrap-t with `H₀` imposed, `B = 999`, Rademacher weights**
  — the recipe above, which needs nothing the lab lacks and costs `B` re-estimations of a
  linear regression. This is free: no trial, no holdout, no new data.
- **The pairs-cluster failure mode is a live hazard here, not a hypothetical.** A region dummy,
  a market dummy or an eligibility flag is exactly a *within-cluster-invariant regressor*. If
  the lab ever resamples whole regions, some resamples will be inestimable. Use the wild
  version, which leaves `X` fixed.
- **Replace any "bootstrap standard error then compare to 1.96" step with a percentile-t
  step** wherever a cluster count is small. The folder should treat bootstrap-se at small `G`
  as a known-inadequate instrument rather than a conservative one — note finding 4 says it can
  err in *either* direction.
- **The `2^G` ceiling is a stopping rule.** At `G ≤ 6` the bootstrap distribution has ≤ 64
  support points; report the result as an improvement with a stated resolution limit, not as a
  calibrated `p`-value.

**Known pitfalls, in the order they will bite.**

1. **Clustering at too fine a level is the error the paper names and the one easiest to make
   here.** Clustering a region contrast on *name* or on *name × date* does not charge the
   dependence that matters. The [2026-11-17] note on clustering as a *design* question is the
   prior authority on choosing the level, and it argues the level follows the sampling and
   assignment design rather than the measured correlation — read it before choosing `G`.
2. **`G` is the sample size for this purpose, and it is tiny at the region level.** Power rises
   with `G`; a region-level contrast on nine groups is a low-power test *after* the size repair,
   so a null there is weak evidence of absence.
3. **This paper is about a regression coefficient's Wald statistic.** The lab's promotion
   statistic is a Sharpe/skill difference on one paired return series. The wild cluster
   bootstrap is not a drop-in for that; the paired block bootstrap already in use is the right
   object there.
4. **Imposing the null is for tests only.** An interval cannot impose it, and the refinement
   argument is weaker there.
5. **Do not import the DGP calibration or the rejection-rate levels as expectations.** They are
   properties of the paper's simulation designs. What transfers is the *ordering* of methods and
   the structural facts (pivotality, inestimability, the `2^G` ceiling).

## Related

- `notes/2026-11-17-which-dependence-structure-licenses-which-standard-error.md` — the closed
  form for the i.i.d. standard error's bias and the statement that the clustered correction is
  itself biased at few clusters. **This note is the repair for that, and the two should be read
  as one item.**
- `notes/2026-11-17-clustering-as-a-design-question-not-a-correlation-question.md` — chooses the
  clustering level, which this note takes as given.
- `notes/2026-12-04-panel-moving-blocks-bootstrap-and-the-rate-collapse.md` — the resampling
  scheme for the case where the dependence has **no** grouping and must be left arbitrary
  within a date; also the source of the `√T`-rate discount.
- `notes/2026-12-04-group-t-statistic-inference-without-a-variance-estimator.md` — the third
  route, which is *conservative* at few groups rather than merely improved, and which that
  source shows outperforms both-dimension clustering at small panel sizes.
- `notes/2026-11-18-covariance-estimation-without-specifying-cross-sectional-dependence.md` —
  Driscoll–Kraay, the alternative when the un-clustered axis is the one with many observations.
