---
title: "Realized semicovariances — the sign decomposition is an exact identity at ANY sampling frequency, but its INFORMATION CONTENT is an infill-asymptotic claim: with no jumps the positive and negative components have the SAME first-order limit, and what separates them at coarse sampling is a co-drift bias proportional to the pair's trailing Sharpe ratio"
authors: Bollerslev, Li, Patton, Quaedvlieg
year: 2020
venue: "Econometrica 88(4), 1515–1551 — a rubric tier-1 name (top peer-reviewed; econometrics rather than finance)."
url: https://doi.org/10.3982/ECTA17056
citations: 70 (Crossref `is-referenced-by-count`, checked 2026-11-29) / 28 (Semantic Scholar by DOI, same date). Both resolved on the first call; the gap is the usual Crossref-vs-S2 coverage difference, not a disagreement about the paper.
sample_period: "Two. (1) The main empirical sample: one-minute TAQ returns, S&P 500 constituents, January 1993 – December 2014 (5,541 trading days); illustrative figures use 30 DJIA names. (2) A deliberate low-frequency extension that is the one relevant here: monthly semicovariances built from DAILY CRSP returns, 1926–2018, averaged over 500 randomly selected stock pairs per month."
markets: "US only. The content that matters here is a limit theorem, which carries no sample at all."
tier: "A. Econometrica, 70 Crossref citations, and the load-bearing results are theorems rather than estimates — they do not decay, are not subject to publication bias, and carry no sample. Methodology honesty is explicit: the authors state in their own conclusion that using daily returns to build monthly semicovariances 'introduces a wedge between the infill asymptotic theory and the empirical measures', which is precisely the caveat this lab needs and which a less careful paper would have omitted."
validation_overlap: false
published_post_2018: true
read: "Full text of the published article from the third author's Duke flat directory, `public.econ.duke.edu/~ap172/BLPQ_Econometrica_2020.pdf`, HTTP 200 first request (3.6 MB; `pdftotext -layout` → 156.1 KB of text; 934 instances of ' the ', zero `( )`-dropout hits, no ASCII shift). Definitions (1), the no-jump first-order limits (2), the co-jump limits, Theorem 2 with its bias and sampling-error terms (6)–(11), §4's forecasting result and the conclusion's low-frequency paragraph were each read in place. The separate appendix PDF was not fetched; the in-paper Appendices A–B were. The LaTeX hats and tildes extract as detached glyphs (`P` for `P̂`), noted so the formulas below are not misread."
anti_lookahead_note: "The paper's §4 reports forecast-loss comparisons over a dated window and its Figure 7 discussion names specific decades and recession episodes. NO forecast-loss number is recorded here, and NO episode, decade or recession narrative is recorded — the event-narrative ban applies even to pre-2018 events. What is recorded is the decomposition identity, the closed-form first-order limits, the structure and sign pattern of the second-order bias terms, and the authors' own statement about what coarse sampling does to all of it: theorems and a stated caveat, no estimates. The empirical samples end in 2014 and 2018, so `validation_overlap` is false. Nothing in this note is post-2023."
---

## Access

One request, same channel and same route as the companion note: the `public.econ.duke.edu/~ap172/`
frameset, in via `list3.html` → `research_v2.html`. Two primaries off one directory listing in two
requests.

## Mechanism

**The identity, which is exact and frequency-free.** For a `d`-dimensional log-price process
sampled on a grid with interval `Δn`, let `Δᵢ X` be the `i`-th return vector, and let `p(x)` and
`n(x)` be the component-wise positive and negative parts. Then

```
Ĉ = Σᵢ (Δᵢ X)(Δᵢ X)'                              realized covariance matrix
P̂ = Σᵢ p(Δᵢ X) p(Δᵢ X)'                           "positive"  (both legs up)
N̂ = Σᵢ n(Δᵢ X) n(Δᵢ X)'                           "negative"  (both legs down)
M̂ = Σᵢ [ p(Δᵢ X) n(Δᵢ X)' + n(Δᵢ X) p(Δᵢ X)' ]    "mixed"     (legs disagree)
```

and

> `Ĉ = P̂ + N̂ + M̂` **for any sampling frequency `Δn`.**

`P̂` and `N̂` are sums of outer products and so are positive semidefinite; `M̂` has identically zero
diagonal and is necessarily indefinite. The companion semibeta note's four quantities are these
three objects' off-diagonal elements, divided by the market's realized variance, with `M̂` split by
which leg carried the minus sign. **The arithmetic is exact at daily frequency.** Everything below
is about whether the *pieces mean what they are claimed to mean* at daily frequency.

**First-order limit, no jumps: the two concordant components are the SAME.** In a continuous
diffusive setting, with `T` normalized to 1 and `ρ` the (possibly stochastic) correlation,

```
plim P̂ⱼₖ = plim N̂ⱼₖ = ψ(ρ),        plim M̂ⱼₖ = −2 ψ(−ρ)
ψ(ρ) = (2π)⁻¹ [ ρ · arccos(−ρ) + √(1 − ρ²) ]
```

`ψ(ρ)` is `E[Z₁Z₂·1{Z₁<0, Z₂<0}]` for a standard bivariate normal pair with correlation `ρ`. Read
this carefully, because it is the most consequential single line in tonight's cluster: **in the
absence of jumps, and at first order, `P` and `N` carry no information about each other's
difference at all.** The concordant-versus-mixed split *is* informative — `ψ` rises toward 1 and
`−2ψ(−ρ)` toward 0 as correlation rises toward 1, so the concordant share of covariance is a
monotone read on correlation — but the `P`-versus-`N` split, which is exactly what a semibeta sort
trades, is **first-order empty** under continuous paths.

**So what separates `P` from `N`?** Three channels, and the paper's contribution is to name and
sign all three:

1. **Directional co-jumps — first order.** With finite-activity jumps,
   `plim P̂ⱼₖ = ψ(ρ) + Σ_s p(ΔXⱼₛ)p(ΔXₖₛ)` and `plim N̂ⱼₖ = ψ(ρ) + Σ_s n(ΔXⱼₛ)n(ΔXₖₛ)`. Jointly
   negative jumps load on `N` only; jointly positive jumps on `P` only. **This is the channel the
   economic story needs**: a semibeta sort is, at first order, a sort on how a name participates in
   large same-signed co-moves.
2. **Co-drifting — a second-order BIAS.** Theorem 2 is a *non*-central limit theorem:
   `Δn^(−1/2) · (P̂₁₂ − P₁₂, N̂₁₂ − N₁₂)' →  (B, −B)' + (L, −L)' + (ζ, −ζ)' + ζ̃ + ξ̃`, where
   ```
   B = (2√(2π))⁻¹ ∫₀ᵀ [ b₁ₛ/v₁ₛ + b₂ₛ/v₂ₛ ] · v₁ₛ v₂ₛ (1 + ρₛ) ds
   ```
   The authors' own gloss: this term "is proportional to the average spot 'Sharpe ratio' of the two
   assets" and "tends to be more pronounced when the two assets drift in the same direction, akin to
   a 'co-drift' type phenomenon." It enters `P̂` with a **plus** and `N̂` with a **minus**.
3. **Dynamic leverage — the other second-order bias.** `L` arises when the volatility matrix is
   partly driven by the same Brownian shock as the price (`σ̃ ≠ 0`); again `+L` in `P̂` and `−L` in
   `N̂`.

**Why the biases exist at all, stated as a general principle worth carrying.** The test functions
defining the semicovariances — `(x₁,x₂) ↦ max{x₁,0}·max{x₂,0}` — are **not globally even**
(`f(x) ≠ f(−x)`). Every estimator built by applying a sign-asymmetric function to returns inherits
a drift bias of this kind; the authors cite three prior instances. The practical form of the rule:
**a quantity that treats up-moves and down-moves differently is biased by the drift, and a quantity
that does not is not.**

**The one line that makes this a risk rather than a curiosity.** The bias and sampling-error terms
enter `P̂` and `N̂` "in exactly opposite ways, which would cancel with each other in the
(aggregated) realized covariance." So the **ordinary** realized covariance — and therefore the
ordinary beta — is clean, while **every semibeta is contaminated**, and the contamination is
largest in exactly the quantity a semibeta strategy trades, the `P`-minus-`N` difference. The
decomposition does not add information for free; it un-cancels a bias.

## Construction recipe

This is an estimator paper, so the "recipe" is the measurement protocol rather than a signal.

1. **Compute the three matrices** as above on whatever grid is available. No tuning parameters, no
   estimation, no window beyond the accumulation period.
2. **Sampling frequency in the paper.** One minute, from TAQ, with the authors noting that reliable
   intraday data confines such work to short recent samples. Their figures use 15-minute and
   one-minute grids; the companion semibeta paper settles on 15 minutes explicitly to trade off
   microstructure noise against infill accuracy.
3. **The low-frequency analogue the authors themselves run, and the sentence to carry.** Their
   conclusion builds **monthly** semicovariances from **daily** CRSP returns over a nine-decade
   sample, and says of it: *"the use of coarser daily returns in the construction of the monthly
   semicovariances introduces a wedge between the infill asymptotic theory and the empirical
   measures, thereby blurring the impact of co-jumps, short-lived co-drifts, and/or leverage
   effects for explaining the differences between the concordant semicovariance components."* They
   still find the concordant-versus-mixed split informative at that frequency; they explicitly
   decline to claim the `P`-versus-`N` split is.
4. **Forecasting use, which is the paper's own application.** Splitting the realized covariance
   into its signed components and letting a HAR-type cascade load on them separately improves
   portfolio-variance forecasts over both a standard HAR and a semivariance-only HAR. The mechanism
   of the improvement is reported qualitatively: the semicovariance-based model's short-horizon
   coefficients are larger and its long-horizon ones smaller, so the forecast **responds faster to
   new information while being more persistent overall**. No loss numbers are recorded here.

## Robustness evidence (qualitative only)

- **The identity needs no robustness** — `Ĉ = P̂ + N̂ + M̂` holds at every frequency by
  construction, as does the semibeta sum `β = β^N + β^P − β^M⁺ − β^M⁻`.
- **The first-order limits and Theorem 2 are theorems** under Itô-semimartingale assumptions the
  authors describe as mild and standard, with the one notable restriction being **finite activity**
  of price jumps, imposed for exposition and stated not to change the numerical implementation.
- **The limiting distribution of the jump-induced sampling error is new to the literature** (the
  authors say so), which is a reason to treat the *inference* side as recent rather than settled —
  and the authors themselves note Theorem 2 is "not directly suitable for the construction of
  confidence intervals," because of the bias terms. **No one should build a t-test on a semibeta
  from this paper's asymptotics.**
- **Decay, publication bias, multiple testing**: not applicable to the theorems. Applicable in full
  to the companion paper's return result, which is a separate note.

## Implementability here

**What this changes about the companion note's candidate, concretely.**

1. **The number of sub-periods, and the surprise that daily data is not the problem.** The bias
   terms scale as `√Δn`. Take the period to be a month of `m ≈ 21` daily bars: `√Δn ≈ 0.22`. Take
   the companion paper's own intraday construction, a day of `m ≈ 26` fifteen-minute bars:
   `√Δn ≈ 0.20`. **These are the same to within a tenth.** So the lab's daily-data constraint does
   *not* put it at a worse place on this axis than the source paper's preferred construction — a
   conclusion worth stating plainly, because the reflex is to assume daily data is disqualifying
   and here it is not.
2. **The horizon, however, is the problem — and this is a DERIVATION, not something the authors
   state.** `B` is proportional to the pair's average spot Sharpe ratio over the accumulation
   period. Per unit of normalized time, a Sharpe ratio scales like `√(calendar length)`: over a day
   the drift is negligible against the volatility (the folder's own
   `2026-08-29-range-based-volatility-estimators.md` records zero drift as "a very good
   approximation at the daily frequency"), while over a month it is not. So the co-drift bias in a
   **monthly** semibeta built from daily bars is materially larger than in a **daily** semibeta
   built from intraday bars, at roughly equal `m`, because `B` itself is bigger — not because the
   grid is coarser. **Flagged as an inference from the stated form of `B` plus the standard
   scaling; the authors neither state nor test it, and this lab should treat it as a hypothesis to
   screen, not a measured fact** (the [2026-11-28] reading of `#517` applies: a proved defect may
   be believed, an unmeasured magnitude may not be imported).
3. **Therefore: the free screen, and it is the one measurement tonight's cluster owes the lab.**
   The bias enters `β^N` with a minus and `β^P` with a plus, and is proportional to the trailing
   Sharpe over the formation window. So a high measured `β^N` is mechanically tilted toward names
   whose own trailing Sharpe over that month was **low** — i.e. toward recent losers. A `β^N` sort
   on daily data may therefore be a **one-month reversal sort in costume**, and short-horizon
   reversal is on this lab's standing excluded list. **The screen: on the train split only, compute
   the monthly `β^N` and the name's own trailing one-month Sharpe (that month's return divided by
   that month's daily return standard deviation) and report (a) their cross-sectional rank
   correlation per rebalance date and (b) the `β^N` quintile spread after double-sorting on, or
   residualising against, that Sharpe.** It is an argsort, a division and a groupby; it costs no
   trial and no holdout read. If (a) is large and (b) collapses, the vein is closed and the lab has
   saved a trial. Note that the companion paper's own control set includes the past month's *raw
   return* (`REV`) but **not** the past month's return scaled by its volatility, which is the
   quantity the theorem points at — so this screen is not something its robustness tables have
   already run.
4. **A second free screen, from the first-order limits.** Under continuous paths with no jumps,
   `P`, `N` and `M` all collapse to fixed functions of `ρ` alone, and `P = N`. So on this panel,
   regress (or rank-correlate) the measured `β^N − β^P` against the realized correlation over the
   same window. **If `β^N − β^P` is largely explained by `ρ`, there is no co-jump content and the
   signal is bias plus noise.** The residual from that fit is the part of the semibeta spread that
   the theory says *can* carry information — and it is a better sorting variable than the raw
   semibeta, for the same reason `ψ(ρ)` is a nuisance rather than a signal.
5. **The large-move channel is where the content is, and this panel has a specific problem with
   it.** The informative first-order channel is **directional co-jumps** — same-signed large moves
   shared by the name and the market. On a global panel with ~15-hour time-zone offsets between
   sessions, a market-wide co-jump is recorded on *different dated bars* for different regions. So
   the one channel the theory says carries information is also the channel most damaged by
   non-synchronous closes. This strengthens the companion note's pitfall 2 from a measurement worry
   to a statement about the signal's main ingredient, and it argues for a **region-matched market
   proxy** or a session-aligned lag rather than a single global proxy.
6. **A use for this that has nothing to do with the return sort.** The paper's own application is
   covariance *forecasting*: letting a cascade load separately on the signed components beats both
   a plain HAR and a semivariance-only HAR. The lab's filed `2026-09-21-har-rv-volatility-cascade.md`
   and the precision-matrix material in `SUMMARY.md`'s estimation sections are where that would
   land, and it is reachable from daily bars at monthly accumulation. Recorded, not aimed at: it is
   a second-moment construction, and second moments of second moments are on the lab's declined
   list — but a **covariance input** to an existing construction is not the same object as a
   vol-of-vol signal, and the distinction is worth keeping straight if a `portfolio-learning`
   candidate ever needs a better covariance.

**What this note does not license.** Nothing here says a semibeta sort works or fails on this
panel. It says the decomposition is exact, its claimed information content is an infill-asymptotic
claim that the authors themselves say is blurred at daily frequency, the `P`-versus-`N` split is
first-order empty without jumps, and the residual separation at coarse sampling is a signed bias
whose direction coincides with an object this lab has already closed. Two free screens settle which
of those is operative here.

## Related

- `2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` — the return result
  this note is the measurement theory for; its pitfall 1 is this note's point 3.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the third member of the
  cluster.
- `2026-08-29-range-based-volatility-estimators.md` — the source of the "zero drift is a very good
  approximation at the daily frequency" fact used in the derivation at point 2, and the folder's
  other note on what a coarse bar can and cannot measure.
- `2026-09-21-har-rv-volatility-cascade.md` — where the forecasting application would land.
- `2026-10-27-modified-rescaled-range-and-the-long-memory-null.md` and `SUMMARY.md`'s "One series,
  many horizons" section — the folder's standing warning about reading a statistic computed at one
  sampling frequency as if it were a property of the process.
- `2026-08-17-short-term-reversal-as-liquidity-provision.md` — the closed object point 3 says a
  daily-frequency `β^N` may be a costume for.
