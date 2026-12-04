---
title: "The Moving Blocks Bootstrap for Panel Linear Regression Models with Individual Fixed Effects"
authors: Gonçalves
year: 2011
venue: Econometric Theory 27(5), 1048–1082 (venue tier 1 — the field's leading econometric-theory journal)
url: https://doi.org/10.1017/S0266466610000630 — read in full from the author's December 2008 Université de Montréal / CIREQ working paper, https://cireqmontreal.com/wp-content/uploads/2012/04/goncalves.pdf (HTTP 200, 353 KB, 35 pages; `pdftotext -layout` → 162 KB of text, 303 lines containing `" the "`, `( )`-dropout check zero, no ASCII shift, title line read before parsing and verified). A one-page conference abstract of the same work is at https://www.nottingham.ac.uk/research/groups/grangercentre/documents/confs/paper-goncalves-2008.pdf (697 bytes of text — abstract only, not the paper; recorded so a later session does not spend a request on it)
citations: 82 (Crossref `is-referenced-by-count`, checked 2026-12-04); 102 (Semantic Scholar, checked 2026-12-04)
sample_period: theorems and Monte Carlo throughout — 2,000 random samples per `(n, T)` cell with 999 bootstrap replications each, over `T ∈ {25, 50, 100}` and `n ∈ {10, 20, …, 100}`. There is no empirical application and no financial data anywhere in the paper; no part of the sample touches 2018–2023
markets: none
tier: A−
validation_overlap: false
published_post_2018: false
---

## Access

First-request fetch from the CIREQ working-paper directory, which is a flat
`/wp-content/uploads/<year>/<month>/<slug>.pdf` store of the shape `research/README.md` keeps
rediscovering (`burns-stat.com` 2026-10-15, `robjhyndman.com/papers/` 2026-10-13). The
published Cambridge Core version was not attempted: `research/README.md` records
`cambridge.org/core` as returning an HTML bot page in place of its PDF endpoint, and the
working paper carries the theorems, the assumptions, the bootstrap algorithm and the full
Monte Carlo study. **Caveat stated once and not repeated: section and theorem numbers below
are the working paper's, and the published version may renumber them.**

## Mechanism

This is the **resampling** half of the object the folder's [2026-11-17/18] cluster covered only
on its **analytic** side, and it is the repair for the pitfall the Driscoll–Kraay note left
open (`#474` pitfall 1: DK is *anticonservative* in finite samples and the note had no fix).

**The construction, in one line: apply the ordinary moving blocks bootstrap of Künsch (1989)
and Liu–Singh (1992) to the `n`-vector of all units observed at date `t`, never to the units.**
Write `Z_t,n = (z_1t, …, z_nt)` for the whole cross-section at date `t`. The MBB draws `k`
block start indices `I_1, …, I_k` i.i.d. uniform on `{0, …, T − ℓ}` and concatenates the blocks
`Z_{I_j+1,n}, …, Z_{I_j+ℓ,n}`, giving a pseudo-panel of length `T = kℓ`. Because a draw takes
**every name's observation for that date together**, the cross-sectional dependence inside a
date is carried over intact and never has to be modelled: *"Because it does not resample the
individual observations directly, the panel MBB is robust to arbitrary forms of cross sectional
dependence."* Serial dependence is handled by the blocks, under a mixing condition.

**The assumption that buys this, and the one that does not.** The paper follows Driscoll–Kraay
in treating the panel as a mixing random field with the **mixing condition imposed only in the
time dimension**: for any pair `(i, j)`, `z_it` and `z_{j,t+k}` become independent as `k → ∞`,
with *"no mixing condition imposed on the cross section dimension"*. Time **stationarity** is
assumed (Assumption 1c) and the author says it is *"mainly imposed to simplify the proofs"* and
could be relaxed with extra conditions on time heterogeneity. Assumption 1e requires the
long-run variance of the cross-sectional *averages* to be positive for all large `(n, T)`,
which **excludes weak cross-sectional dependence and excludes cross-sectional independence
outright** (`det B_nT → 0` in that case). The leading example where 1e *holds* is a **time-varying
factor common to all individuals** — i.e. exactly an equity panel with a market factor.

**The result that matters most here is not the bootstrap. It is the rate.** Under those
assumptions the fixed-effects estimator is

> **`√T`-convergent, not `√(nT)`-convergent, "despite the fact that T and n are large".**

The author states the reason plainly: *"Because individuals are allowed to be arbitrarily
dependent, our results only exploit the time series variation, which explains the slower rate
of convergence."* When a common factor is present, **widening the cross-section buys no
precision at all** for a pooled slope; the effective sample size is the number of **dates**.
The paper also records the discontinuity: under cross-sectional *mixing* (Hansen 2007's
setting) the rate returns to `√(nT)`, and the author conjectures — does not prove — that the
same test statistics stay valid either side of the discontinuity.

## Construction recipe

1. **Estimate** the pooled/fixed-effects slope `β̂` as usual. Form the per-name demeaned scores
   `ŝ_it = (x_it − x̄_i) ε̂_it` and the **date-level cross-sectional average**
   `ŝ_nt = n⁻¹ Σ_i ŝ_it`. Everything downstream runs on the `T`-vector `{ŝ_nt}`, so the
   cross-sectional width costs one `groupby(date)` and no `n × n` matrix.
2. **Choose the block length `ℓ`.** The paper's stated, implementable rule: *"we exploit the
   asymptotic equivalence between the MBB and the Bartlett kernel variance estimators and use
   the integer part of the automatic bandwidth chosen by Andrews' automatic procedure"* —
   i.e. Andrews (1991) data-driven bandwidth from an AR(1) fitted to `{ŝ_nt}`, truncated to an
   integer. The admissible range is the theorem's: `ℓ_T → ∞` with `ℓ_T = o(√T)`.
3. **Resample dates in blocks**, as above, to get `(y*_it, x*_it)`; re-estimate the
   fixed-effects slope `β̂*` on the pseudo-panel.
4. **Studentize with the Götze–Künsch (1996) bootstrap variance**, adapted to the panel: with
   `ŝ*_n,(j−1)ℓ+t` the bootstrap date-level score averages,
   `B̂* = k⁻¹ Σ_{j=1..k} (ℓ^{−1/2} Σ_{t=1..ℓ} ŝ*_n,(j−1)ℓ+t)(·)'`, and
   `Ĉ* = Â*⁻¹ B̂* Â*⁻¹`. Form `t* = √T (β̂* − β̂)/√(Ĉ*_{11})`.
   The paper proves consistency for both the percentile and the **percentile-t** (Wald) form
   (Theorems 3.1 and 3.2); the percentile-t is the one to use.
5. **Read critical values off the `t*` distribution**, not off a normal. A Wald version for
   `H₀: Rβ = r` is given explicitly.
6. **Do not centre on the data when a null is being tested** — the bootstrap Wald is centred on
   `β̂`, which is the right centring for a confidence interval; see the companion note on
   imposing the null when the object is a test.

**The naive variant and when it is enough.** Replacing `B̂*` with the *same formula as the
original-data estimator* evaluated on bootstrap data ("N-MBB") is nearly as good and simpler;
with `ℓ = 1` it reproduces fixed-`b` asymptotics almost exactly (Gonçalves–Vogelsang 2008).
`ℓ = 1` — the i.i.d. date bootstrap — is explicitly **not** adequate when serial dependence is
real; see below.

## Robustness evidence (qualitative only)

The evidence is simulation and theorem; there is no replication literature on this paper and
no empirical application in it, which is the gap behind the `A−` rather than `A`.

**Design.** A linear panel with a one-factor structure in *both* the errors and each of three
regressors: `ε_it = λ f_t + e_it` with `f_t` and `e_it` each AR(1) in `ρ`, giving within-name
serial correlation `ρ^τ` and between-name equicorrelation `λ²ρ^τ`. Cases
`λ² ∈ {0, 0.5}` × `ρ ∈ {0, 0.5, 0.9}`. Nominal 95% two-sided intervals for one slope.

**Qualitative findings, in the order they matter.**

1. **The normal approximation to a DK-studentized statistic is severely anticonservative when
   serial dependence is strong**, and lengthening the panel repairs it only slowly — coverage of
   a nominal-95% interval sits in the low-to-mid 60s at the shortest `T` under `ρ = 0.9`, rising
   only into the mid-70s by the longest `T` considered. **Quadrupling `T` does not fix it.**
2. **The MBB with a data-driven block length is the best of the six methods compared in every
   cell**, and at the hardest cell (`ρ = 0.9`, cross-sectional correlation present, shortest
   panel) it recovers coverage into the high-80s-to-low-90s against the same design's low-60s
   for the normal. Vogelsang's fixed-`b` is intermediate; the i.i.d. date bootstrap (`ℓ = 1`)
   is barely better than the normal.
3. **Coverage is essentially flat in `n` at every `(λ, ρ, T)`.** This is the simulation's
   version of the rate result: the cross-section is not an inference resource.
4. **The selected block length tracks the serial dependence and the panel length, and is small.**
   Averages reported: ≈1.6 with no serial correlation; ≈2.0 / 2.7 / 3.5 at moderate
   dependence for the three panel lengths; ≈4.4 / 7.9 / 12.2 at strong dependence. So the rule
   in step 2 is not a formality — it moves by a factor of ~7 across the designs.
5. **The cross-sectionally independent case is formally excluded and empirically fine.** With
   `λ = 0`, Assumption 1e fails, yet the simulations show DK and the MBB *"continue to be
   valid in this case"*. Distortions are smaller throughout. So the method is not fragile to
   getting the dependence regime wrong in that direction.

**The explicit tension with this folder's own record, and its resolution.** The
[2026-11-18] Hidalgo–Schafgans note recorded that source's statement that the moving-block
bootstrap *"is sensitive to the chosen blocksize"* and is *"not even valid"* when temporal
dependence is **heterogeneous** across units, and on that basis recommended a frequency-domain
wild bootstrap over the MBB. **Both are right and they do not collide.** Gonçalves's validity
proof assumes a **time-stationary** mixing random field (Assumption 1c), and the author says
so and says what relaxing it would cost; Hidalgo–Schafgans's objection is precisely about
dropping that. The honest joint reading: *the panel MBB is proved valid under time
stationarity and is the best-performing method in simulations calibrated to a common factor;
it has no proof, and an explicit adverse opinion from a Tier-1 source, under heterogeneous
temporal dependence.* Neither source has been replicated against the other.

## Implementability here

**What this is for.** Not a strategy. It is the instrument for any claim the lab states as a
`t` on a **pooled name × date panel** — a pooled IC, a pooled score–return slope, a pooled
balance or confound regression. `experiments/learnings.md` contains many such statements
(pooled ICs with `t`-values, pooled rank correlations, pooled regional slopes). Validation is
1,562 daily dates or ~72 month-ends, so `T` is comfortably above the `T = 25` floor at which
the simulations are worst, and the daily grid is two orders of magnitude above it.

**The single most consequential item is free and is a discount, not a method.** If the panel
carries a common factor — and an equity panel does, by construction — then a pooled estimator's
convergence rate is **`√T`, not `√(nT)`**. Any `t` computed with `nT` in the denominator, or
any standard error that falls as names are added, is **overstated by a factor of order `√n`**.
At ~1,000 eligible names that is a factor of order 30. **This does not require a new
measurement to apply; it requires reading how each existing pooled `t` was computed.** Three
riders, stated so the discount is not over-applied:

- It bites on a **pooled** statistic whose dependence across names was not charged. A
  Fama–MacBeth-style statistic that is already an average of per-date estimates with a
  time-series standard error has **already** paid it — that construction's effective sample
  size is `T` by design. The discount is for the `nT`-denominator form.
- It is about **inference**, not about the point estimate. A pooled IC's *value* is not wrong;
  its error bar is.
- It is a statement about the regime where cross-sectional dependence does **not** decay.
  Under cross-sectional mixing the rate returns to `√(nT)` (Hansen 2007). Which regime a
  demeaned or residualised panel is in is an empirical question the lab has not answered.

**Concrete adaptation of the method itself.**

- **The resampling unit is the date, in blocks — never the name.** This composes with the
  lab's existing instruments rather than replacing them: the paired stationary block bootstrap
  already in use runs on a `n = 1` portfolio return series; this runs the same operation on the
  `T`-vector of date-level score averages. The code is the same shape.
- **`ℓ` by Andrews (1991) on `{ŝ_nt}`, integer part.** With `T = 1,562` daily dates the
  admissible ceiling `ℓ = o(√T)` is ~39, which is loose; the binding consideration is the
  measured serial dependence of the date-level score average, and the paper's own selections
  suggest single digits unless that dependence is strong.
- **Percentile-t, not percentile, and not bootstrap-se.** The companion note explains why this
  is not a stylistic choice.

**Known pitfalls, in the order they will bite.**

1. **The rate result cuts against the lab's instinct that the v2 panel's width bought
   statistical power.** It bought *diversification* in the portfolio and *breadth* for sorting;
   under a common factor it bought **nothing** for the precision of a pooled slope. Do not
   quote panel width as evidence that a pooled `t` is now more reliable than it was on the
   140-name panel.
2. **Time stationarity is the load-bearing assumption and this lab's window is not obviously
   stationary.** See the tension above. If the lab wants an instrument with no stationarity
   requirement at all, the third note tonight has one.
3. **This is for a slope, not for a Sharpe or a skill difference.** The theorems are for
   fixed-effects OLS on a panel. The lab's headline statistic is a difference of Sharpes on one
   paired return series, which is `notes/2026-08-24-testing-differences-of-sharpe-ratios.md`'s
   object and is untouched here.
4. **Do not import the simulation's dependence calibration.** `λ² = 0.5` and `ρ = 0.9` are
   simulator inputs chosen to be hard, not measurements of anything.
5. **The block bootstrap resamples blocks from inside the window it is given**, so it cannot
   manufacture information about dependence at horizons longer than the window — a limitation
   `experiments/learnings.md` has already recorded for the lab's own use of a block bootstrap.

## Related

- `notes/2026-11-18-covariance-estimation-without-specifying-cross-sectional-dependence.md` —
  Driscoll–Kraay, the analytic estimator this paper's MBB is the resampling alternative to, and
  whose finite-sample anticonservatism (`#474` pitfall 1) this paper repairs. Read that note
  first; this one assumes it.
- `notes/2026-11-18-inference-without-a-bandwidth-and-the-distortion-that-does-not-shrink.md` —
  the source that calls the MBB invalid under heterogeneous temporal dependence. The tension is
  stated and resolved above; do not treat either as superseding the other.
- `notes/2026-11-17-which-dependence-structure-licenses-which-standard-error.md` and
  `notes/2026-11-17-clustering-as-a-design-question-not-a-correlation-question.md` — the
  licensing question for the analytic route.
- `notes/2026-12-04-wild-cluster-bootstrap-and-the-few-cluster-floor.md` — the other resampling
  scheme, for the case where the dependence has a known grouping and the groups are few.
- `notes/2026-12-04-group-t-statistic-inference-without-a-variance-estimator.md` — the
  no-block-length, no-bandwidth alternative, valid without time stationarity.
- `notes/2026-12-03-estimating-a-tail-exponent-bias-and-the-standard-error.md` — the
  Gabaix–Ibragimov serial-dependence bias that prompted this aim; this note supplies the
  resampling route those authors name and **does not** supply a correction for the tail index's
  own bias, which remains open.
