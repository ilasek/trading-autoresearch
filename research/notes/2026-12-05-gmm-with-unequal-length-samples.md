---
title: "Using Samples of Unequal Length in Generalized Method of Moments Estimation" — read for the adjusted-moment estimator, the theorem that using all the data NAIVELY can be worse than truncating, and the extension to series that differ at both ends
authors: Lynch, Wachter
year: 2013
venue: Journal of Financial and Quantitative Analysis 48(1), 277–307 (venue tier 1). Read in full from the NBER working-paper version (w14411, October 2008, revised June 2011); section, theorem and equation numbers below are the WORKING PAPER's
url: https://doi.org/10.1017/S0022109013000070 — body read at https://www.nber.org/system/files/working_papers/w14411/w14411.pdf (418 KB; `pdftotext -layout` → 127 KB of text, 886 instances of `" the "`, `( )`-dropout check zero)
citations: 38 (Semantic Scholar, checked 2026-12-05); 28 (Crossref `is-referenced-by-count`, checked 2026-12-05); the NBER working paper carries its own DOI 10.3386/w14411
sample_period: US annual data 1881–2005 (Shiller, S&P 500, smoothed earnings-price ratio); international MSCI indices monthly 1975–2005 compounded to annual. Monte Carlo throughout section 3. No part of the sample touches 2018–2023
markets: S&P 500 as the long-history asset; EAFE and its Asia-Pacific, Europe-ex-UK, Europe-with-UK and Scandinavia sub-indices as short-history assets; USD returns deflated by US CPI
tier: B
validation_overlap: false
published_post_2018: false
---

## Mechanism

Same problem as the Stambaugh note filed alongside this one, solved in a setting that drops
the assumption this lab cannot defend. Stambaugh's closed form needs i.i.d. multivariate
normal returns and **nested** (monotone) history coverage. This paper works in GMM: the only
assumptions are **mixing and stationarity** of the underlying process, the estimand is any
moment condition `E[f(x_t, θ₀)] = 0` rather than specifically a mean and covariance, and
the data pattern may differ at both the start and the end of the sample.

The economic content is identical and the algebra is recognisably the same object. Partition
the data into `x₁t` (observed over the whole sample, `t = 1…T`) and `x₂t` (observed only for
the last `λT` periods), and partition the moment conditions into `f₁`, which depends only on
`x₁t`, and `f₂`, which depends on both. The informational channel is that if the long-history
moment condition's sample average over the **overlap** deviates from its full-sample average,
and the two moment conditions are correlated, then the short-history moment condition's
overlap average is deviating too, in a signed and estimable way.

**The result that makes this worth a note of its own is a negative one.** There are two
obvious things to do with unequal histories: truncate (the "short" estimator — standard GMM),
or just feed in all the data you have (the "long" estimator). The paper proves the long
estimator **is not necessarily more efficient than the short one**: the relevant matrix
difference `S − S^L = (1−λ)·[[S₁₁, S₁₂],[S₂₁, 0]]` *"will generally not be positive
semi-definite"*. Its own gloss: *"it is not sufficient to simply include the full data in the
estimation. The non-overlapping part of the sample must be introduced in precisely the right
way to produce a gain in efficiency."* Using more data can cost you precision if it is used
carelessly — which is the single most transferable sentence in the cluster, because the
careless version is the one a researcher reaches for first.

## Construction recipe

Let `S = Σ_τ R(τ)` be the spectral density (long-run covariance) matrix of the moment
conditions, partitioned conformably, and define the regression of the second block on the
first and its residual variance:

- `B₂₁ = S₂₁ S₁₁⁻¹`
- `Σ = S₂₂ − S₂₁ S₁₁⁻¹ S₁₂`

Write `g₁,T` for the full-sample average of `f₁`, `g₁,λT` for its average over the overlap,
`g₁,(1−λ)T` for its average over the non-overlapping head, and `g₂,λT` for the short block's
only available average. Four estimators (the paper's 2–5):

1. **Short** (= standard GMM): minimise the quadratic form in `[g₁,λT, g₂,λT]` with weight
   `Ŝ_T⁻¹`. Throws the head away.
2. **Long**: the same with `g₁,λT` replaced by `g₁,T`. Uses everything, naively.
3. **Adjusted-moment** — the one to implement:

       g₂,T^A(θ) = g₂,λT(θ) + B̂₂₁,λT · (g₁,T(θ) − g₁,λT(θ))

   then minimise the quadratic form in `[g₁,T, g₂,T^A]` with weight `(Ŝ_T^A)⁻¹`. Note the
   exact correspondence with Stambaugh's `Ê₂ = Ê₂,S + B̂(Ê₁ − Ê₁,S)`: same correction, same
   sign, with the long-run covariance in place of the i.i.d. one. The paper's own intuition:
   *"If `g₁` is below average in the second part of the sample, and if `g₁` and `g₂` are
   positively correlated, `g₂` is also likely to be below average. Thus the estimate of
   `E[f₂(x₀, θ)]` should be adjusted upward relative to `g₂`."*
4. **Over-identified**: treat the head and the overlap as **separate** moment conditions —
   minimise the quadratic form in `[g₁,(1−λ)T, g₁,λT, g₂,λT]` with weight `(Ŝ_T^I)⁻¹`. This
   is the form that extends cleanly to complicated missing patterns.

**Theorem 1.** The adjusted-moment and over-identified estimators have identical asymptotic
distributions; both are more efficient than the short estimator; both are more efficient than
the long estimator. **Theorem 2.** The adjusted-moment estimator beats both short and long
even when the weighting matrix is deliberately inefficient (chosen for small-sample reasons
and merely converging to some positive-definite `W`).

**Extension to arbitrary patterns (section 4).** Cut the sample at every point where any
moment condition starts or ends; this gives disjoint intervals `1…n` with length fractions
`λ₁…λ_n` summing to 1; apply the over-identified construction across them. This is the route
that covers **different end dates** as well as different start dates, and therefore the route
around the nesting requirement that blocks Stambaugh's closed form.

**One stated regularity condition worth carrying.** Under general dependence assumptions the
number of blocks must stay **fixed asymptotically**. The paper says explicitly that this is
what distinguishes its problem from mixed-frequency data (Ghysels–Santa-Clara–Valkanov).

## Robustness evidence (qualitative only)

- The efficiency claims are **theorems** with appendix proofs, resting on asymptotic
  independence and joint normality of sums over disjoint intervals, obtained from a standard
  mixing assumption (White–Domowitz). They do not need replication to be valid; what needs
  checking is whether the assumptions hold in an application.
- A Monte Carlo (section 3) addresses the obvious objection to an asymptotic efficiency
  result — whether the gain survives in small samples — and is deliberately built around
  **predictive regressions with a persistent regressor**, the setting where asymptotics are
  known to fail noticeably (Stambaugh 1999 and others are cited for this). The paper reports
  that the standard-error reductions hold in small samples too. Per this folder's standing
  rule, the **ordering** transfers and the simulated levels do not.
- The international application finds that using the full sample moves point estimates and
  standard errors **for the long-history asset as well as the short-history ones**, which is
  the non-obvious half of the mechanism. The paper's dated estimates are deliberately not
  recorded here.
- **Gaps, stated plainly.** Citation count is modest for a Tier-1 venue (38 S2 / 28
  Crossref), there is no independent replication, and the authors leave open *which* of the
  two efficient estimators has better finite-sample behaviour — so a user has to pick one
  without guidance. Transaction costs are irrelevant to the paper and are not modelled.
  Tier B on the replication and single-application gaps, not on the venue.

## Implementability here

- **This is the estimator the lab's panel actually needs**, because the lab's columns differ
  at both ends (a name enters when it becomes eligible and can leave on delisting or loss of
  eligibility) and because daily equity returns are not i.i.d. The spectral-density matrix
  `S` admits serial dependence by construction, so the adjusted-moment correction is defined
  on exactly the data the lab has.
- **Where it bites in the existing shelf.** Any construction the lab runs that estimates a
  moment on a trailing window across a ragged panel is a special case: a cross-sectional mean
  or variance over a formation window, a regression slope (beta, a residual construction, a
  peer-weighted average), a correlation feeding a clustering or decorrelation screen. In each
  the currently-implied choice is "short" (drop short-history names) or "long" (compute on
  whatever is there), and this paper says **the second is not safely better than the first** —
  which is the opposite of the intuition a `min_periods` argument encourages.
- **A free, no-trial measurement.** For one existing lead, recompute its score three ways on
  train/validation — short, long, adjusted-moment with the long-history eligible names as
  block 1 — and report how many names change band membership between them. If "long" and
  "adjusted-moment" differ materially, the lab has been using the estimator this paper proves
  is not guaranteed to be an improvement.
- **Cost of implementation.** `B̂₂₁` requires an estimate of the long-run covariance between
  the two blocks of moment conditions, i.e. a HAC-type estimate with a bandwidth — the one
  piece of machinery the lab is told not to pursue further as an inference object. **Read
  that carefully: here it enters as a PLUG-IN inside a point estimator, not as a standard
  error.** The folder's standing prohibition is on importing further inference methodology,
  not on using a long-run covariance as an input to an estimator; this note does not reopen
  that axis and claims nothing about any `t`-statistic.
- **Known pitfalls.** With `n` intervals the over-identified form has a weighting matrix of
  growing dimension, and the fixed-block-count condition means a panel chopped into hundreds
  of intervals (which ~1,400 names with distinct admission dates would produce) is outside the
  stated asymptotics. The practical adaptation is to **bucket** names into a few history-length
  cohorts and treat each cohort as one block — which is Stambaugh's `J` start dates again, now
  without the nesting requirement. The number of cohorts is a design choice the paper does not
  make for you.

## Related

- `notes/2026-12-05-investments-whose-histories-differ-in-length.md` — the i.i.d.-normal
  closed form and the Bayesian estimation-risk treatment; this note is its assumption-light
  generalisation, and that note's own GMM reading (its equations 23–25) is the hinge.
- `notes/2026-12-05-nearest-correlation-matrix-from-pairwise-complete-data.md` — what to do
  when the ragged panel has already produced an inconsistent second-moment matrix.
- `notes/2026-11-18-the-unbalanced-panel-formula-and-when-not-to-use-it.md` — the standard-error
  object on the same panel shape; explicitly a different question from this one.
- `notes/2026-09-13-listing-age-as-a-level-effect.md` — the reason the "short" estimator's
  dropped set is not innocuous.
