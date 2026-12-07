---
title: "On More Robust Estimation of Skewness and Kurtosis (working-paper subtitle: Simulation and Application to the S&P500 Index)"
authors: Kim, White
year: 2004
venue: Finance Research Letters 1(1), 56–73 (Tier 2 — peer-reviewed letters journal; Halbert White is a methodologist with a long track record in exactly this area)
url: https://doi.org/10.1016/S1544-6123(03)00003-5 — version read in full: the September 2003 working paper, https://c.mql5.com/forextsd/forum/114/sp500_fourth_moments.pdf
citations: 406 (Crossref is-referenced-by-count on 10.1016/S1544-6123(03)00003-5, checked 2026-12-07; Semantic Scholar returned HTTP 429)
sample_period: simulation study (no market data); the single empirical application uses a daily equity-index series of about 5,000 observations ending mid-2001
markets: one US equity index (application); four parametric data-generating processes and a two-component mixture (simulation)
tier: B
validation_overlap: false
published_post_2018: false
---

Read in full: the 2003 working-paper version, 37 KB of extracted text, 269 instances of `" the "`,
zero `( )` dropout, correct title line. The published *Finance Research Letters* article is the
same content at letters length; the working paper carries the figures' discussion and the appendix
and is the better primary. The empirical application is summarised here **qualitatively only** —
this folder's anti-lookahead rule forbids dated series statistics and the mechanism does not need
them.

## Mechanism

This is not a return-predicting mechanism. It is a statement about an **estimator** that this lab
already uses as a characteristic, and the claim is that the estimator and the quantity it is
supposed to measure are different objects at the sample sizes finance works with.

The conventional coefficients are `SK1 = E[((y−µ)/σ)³]` and `KR1 = E[((y−µ)/σ)⁴] − 3`, estimated by
the standardised third and fourth **sample averages**. A sample average is not robust; raising the
deviations to the third and fourth power amplifies the non-robustness rather than leaving it
unchanged. The consequence the paper draws out is sharp: a large value of `SK1` or `KR1` does not
distinguish "the distribution really is asymmetric / heavy-tailed" from "one or a few observations
are extreme", so **a large value cannot be given an interpretation at all**. The statistics
literature has robust replacements built from **quantiles**, which the finance literature had
(as of this paper) essentially ignored for the third and fourth moments while adopting them freely
for location (median) and dispersion (interquartile range).

The authors' preferred reading of a daily equity return series after the exercise is a **mixture**:
a predominant component that is nearly symmetric with mild excess kurtosis, plus a rare component
that generates the extreme observations. On that reading, the conventional moments are mostly
measuring the rare component's size and the robust measures are mostly measuring the predominant
component's shape — two different quantities, neither wrong, routinely conflated.

## Construction recipe

All of the following are computable from the empirical quantiles of any return series; `Qᵢ` is the
`i`-th quartile, `Eᵢ = F⁻¹(i/8)` the `i`-th octile. Each robust measure below is reported **centred
at its standard-normal value**, so zero means "Gaussian-shaped on this axis".

**Skewness.**

- `SK1` — conventional standardised third sample moment. Baseline, not robust.
- `SK2` — **Bowley (1920)**: `(Q3 + Q1 − 2Q2) / (Q3 − Q1)`. Zero for any symmetric distribution;
  bounded in `[−1, 1]` by construction, `+1` extreme right skew, `−1` extreme left.
- `SK3(α)` — **Hinkley (1975)**, the Bowley generalisation:
  `(F⁻¹(1−α) + F⁻¹(α) − 2Q2) / (F⁻¹(1−α) − F⁻¹(α))`, for `α ∈ (0, 0.5)`; Bowley is `α = 0.25`.
  The choice of `α` is undetermined, which is a real nuisance parameter and not a free knob.
- `SK3` (no argument) — **Groeneveld–Meeden (1984)**, which removes `α` by integrating it out over
  `(0, 0.5)`; the integral collapses to the closed form `(µ − Q2) / E|y − Q2|`. Zero for symmetric
  distributions, bounded in `[−1, 1]`.
- `SK4` — **Pearson**: `(µ − Q2) / σ`, i.e. Groeneveld–Meeden with the standard deviation in the
  denominator instead of the mean absolute deviation from the median.

Groeneveld–Meeden state four axioms a skewness coefficient should satisfy — (i) invariance to
`y ↦ ay + b` for `a > 0`; (ii) zero under symmetry; (iii) `γ(−y) = −γ(y)`; (iv) monotone in van
Zwet's skewness ordering of distributions. `SK1`, `SK2` and `SK3` satisfy all four; **`SK4`
satisfies only (i)–(iii)**, so the Pearson measure is the one to drop if only one is kept.

**Kurtosis.**

- `KR1` — conventional, baseline, not robust.
- `KR2` — **Moors (1988)**, octile-based: `((E7 − E5) + (E3 − E1)) / (E6 − E2) − 1.23`. The
  rationale is Moors' reading of conventional kurtosis as dispersion of the distribution **around
  the two points `µ ± σ`**, which the numerator reproduces from octiles. `1.23` is the raw value
  under `N(0,1)` (`E1 = −E7 = −1.15`, `E2 = −E6 = −0.68`, `E3 = −E5 = −0.32`).
- `KR3` — **Hogg (1972, 1974)**: `(U₀.₀₅ − L₀.₀₅) / (U₀.₅ − L₀.₅) − 2.59`, where `U_α` and `L_α` are
  the **means of the upper and lower `α` tails**, `U_α = α⁻¹∫_{1−α}^{1} F⁻¹(y)dy` and symmetrically
  for `L_α`. The authors adopt Hogg's own simulation-selected `α = 0.05`, `β = 0.5`; the `N(0,1)`
  centring constant is `2.59` (`U₀.₀₅ = 2.06`, `U₀.₅ = 0.80`).
- `KR4` — **Crow–Siddiqui (1967)**: `(F⁻¹(0.975) + F⁻¹(0.025)) / (F⁻¹(0.75) − F⁻¹(0.25)) − 2.91`.

Of all of these, **only `SK4` requires a second moment to exist; none of the others requires any
moment to exist.** That is the structural reason they behave differently, not a tuning artefact.

## Robustness evidence (qualitative only)

The evidence is a Monte Carlo study — four data-generating processes (`N(0,1)`; Student-`t` with 10
and 5 degrees of freedom; a mean-shifted lognormal), sample sizes `N ∈ {50, 250, 500, 1000, 2500,
5000}`, 1,000 replications — run in three configurations: clean, one injected outlier, and a
recurring-outlier mixture. Findings, in the order they matter for this lab:

1. **Clean samples.** `SK1`'s sampling distribution widens markedly as the generating distribution
   goes from Gaussian to `t`(10) to `t`(5); `KR1` is worse, and for `t`(5) its sampling
   distribution is still centred far from the true value **at `N = 5000`**. All four robust
   skewness measures are stable and nearly identical across the four generating distributions, and
   for the asymmetric case stay near the limiting value **even at `N = 50`**. `KR2` and `KR4` show
   no such problem; `KR3` carries a small finite-sample bias below `N ≈ 1000`.
2. **One outlier.** The outlier's size is calibrated as a multiple of the series' own 25th
   percentile (the authors' calibration is about 49× in magnitude, taken from the largest single
   move in their index sample). `SK2` and `KR2` are **completely unaffected** — a single
   observation cannot move a quartile or an octile. `SK3` and `SK4` are shifted, because they
   contain `µ` and `σ`. `KR1`'s centre moves to **between 150 and 300** when the truth is between
   0 and 6, worst at `N ≈ 1000`, and is still between 80 and 200 at `N = 5000`. `SK1`'s centre sits
   between −13 and −10 at its worst, around `N ≈ 500`, against a truth of 0 for symmetric cases.
   **This is the paper's single most useful number: one observation in a thousand can move the
   conventional fourth-moment statistic by a factor of thirty.**
3. **Recurring outliers (the mixture, `0.9988·D(0,1) + 0.0012·D(−7,10)`, calibrated so that the
   rare component's scale ratio is about 10.6×).** Here the result **reverses the usual asymptotic
   intuition and is the finding this lab should carry**: the dispersion of `SK1`'s and `KR1`'s
   sampling distributions **increases with `N`**, because a larger sample is more likely to contain
   outliers at all. At `N = 5000` the centre of `SK1` is still far from the truth. The robust
   measures show small dispersion even at small `N` and no finite-sample bias; `KR2` and `KR4`
   converge quickly, `KR3` after about `N = 500`. **A longer formation window does not stabilise a
   moment-based skewness or kurtosis estimate when returns are a mixture — it can destabilise it.**
4. **The application, qualitatively.** On the authors' index series, deleting the single largest
   observation collapses the conventional skewness and kurtosis estimates by roughly an order of
   magnitude while every quantile-based measure barely moves; the robust measures indicate very
   little asymmetry and mild rather than dramatic excess kurtosis. The authors do not claim to have
   refuted the stylised facts, and explicitly offer the exercise as a reason to compute the robust
   measures routinely rather than as a replacement result.

Honest gaps: one index, one country, one application; no cross-sectional test and no portfolio, so
this source says nothing about whether any of these measures predicts returns. The simulation
design is pre-specified and the negative results are reported, which is the methodology-honesty
column; multiple testing does not arise. No independent replication of the application is known to
this folder, but the underlying statistical results (Bowley, Hogg, Moors, Groeneveld–Meeden,
Crow–Siddiqui) are long-established primitives rather than this paper's claims.

## Implementability here

**Protocol v3, the ~1,400-name point-in-time panel.** Every measure above is a function of order
statistics of a single name's own daily closes, so all of them are computable from `prices` alone,
in one vectorised pass per rebalance date, at negligible cost — `np.nanpercentile` along the time
axis over a rolling window. There is no estimation, no fit, no walk-forward bookkeeping, and
nothing to leak: a quantile of the trailing window is as causal as a mean of it. This is about as
cheap as a new characteristic can be on this panel.

**The reason it is worth a measurement rather than a trial.** The lab's own skewness object is
`skew252`, the standardised third sample moment of 252 daily returns, and it appears in
`experiments/learnings.md` as a member of the 12-feature leak-free block with a partial IC of
about `0.0095` — under the threshold the lab reads as resolvable, inside a block whose causal
expanding-window skill is a null. The source above says that at `N = 252`, under a
recurring-outlier mixture, `SK1` is **near the worst-behaved point of its own sampling
distribution** and its dispersion is not shrinking in the way a longer window would suggest. So
the lab's null is a null **on that estimator**, and it is not yet a null on distributional
asymmetry. Whether the two differ is a free, train-only measurement: compute `skew252` and `SK2`
(Bowley, on the same 252-day window) on one train date and take their rank correlation across the
eligible panel. **If the correlation is high, the lab's existing null transfers and the whole vein
closes for free. If it is low, the lab has never measured the object it thought it measured.**
That is the pre-registered screen; it costs no trial and no holdout look.

Three pitfalls, stated so they are not rediscovered.

- **Bowley's immunity is also its weakness.** `SK2` is a function of three quantiles of the
  interior of the distribution. A long-only book that wants the extreme right tail will not find it
  in `SK2` by construction. Conversely that is exactly why `SK2` is **not** the lab's already-refused
  `MAX` object in disguise — `MAX` is the sample maximum, `SK2` cannot see it — and a session
  proposing `SK2` should say so explicitly rather than let the resemblance decide.
- **The `α` in `SK3(α)` is a specification curve**, and this lab has measured what a specification
  curve costs. Use the Groeneveld–Meeden integrated form, which has no `α`, or pre-register
  `α = 0.25`; do not scan `α`.
- **Centring constants assume continuous quantiles.** The `1.23`, `2.59` and `2.91` above are
  `N(0,1)` population values. With 252 daily observations and a discrete empirical quantile the
  centring is approximate, so the *level* of a centred kurtosis measure is not interpretable on
  this window even where its *cross-sectional rank* is. Rank, do not level.

**What this is not.** It is not an argument that investors price skewness. The folder's prospect
theory / lottery / MAX / skewness-preference neighbourhood is closed by the [2026-12-06] open
question, and nothing here reopens it: this note is about the estimator, and its product is a
free diagnostic on a characteristic the lab already computes.

## Related

- `notes/2026-12-07-l-moments-as-distribution-summaries.md` — the other, more systematic answer to
  the same question (linear rather than quantile functionals of the order statistics), including
  the one that is a direct robust replacement for the variance.
- `notes/2026-12-07-which-parts-of-a-return-distribution-are-priced.md` — the only
  cross-sectional, multi-market portfolio evidence this folder has on distributional shape, and it
  is a null on higher moments with a **non-monotone** skewness pattern, which bears directly on
  reading an IC of `skew252` as evidence.
- `notes/2026-09-17-coskewness-and-the-third-moment-estimation-window.md` and
  `notes/2026-09-01-max-lottery-extreme-positive-returns.md` — the lab's two closed third-moment
  objects. The tension is explicit and in the lab's favour on the mechanism and against it on the
  estimator: both were measured with sample moments, which is what this source says not to trust;
  but the `MAX`/`MIN` sign test that closed the lottery object is quantile-free and is unaffected.
- `notes/2026-08-26-skewness-and-concentration-of-stock-returns.md` — the distributional fact that
  makes the mixture reading plausible on single names.
- `notes/2026-12-06-prospect-theory-value-of-the-past-return-distribution.md` — the composite that
  the [2026-12-06] audit lesson was derived from; this note is the same lesson applied one level
  down, to the *estimators* of the inputs rather than to the composite.
