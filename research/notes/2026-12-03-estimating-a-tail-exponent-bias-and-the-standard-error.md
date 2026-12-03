---
title: "What it COSTS to estimate a tail exponent from n extreme observations — the `Rank − 1/2` shift that removes the leading-order bias of the log-log rank regression, the closed-form standard error ζ·sqrt(2/n) that the regression itself understates by nearly an order of magnitude, the serial dependence that breaks both, and the open problem the authors leave behind: how many extreme observations to use"
authors: Gabaix, Ibragimov
year: 2011
venue: "Journal of Business & Economic Statistics 29(1), 24–39 — Tier 1 for an econometric-method source (JBES is a leading peer-reviewed statistics-in-economics journal). Full text read from NBER Technical Working Paper 342, the pre-publication version by the same two authors under the same title."
url: https://doi.org/10.1198/jbes.2009.06157
citations: "651 (Semantic Scholar, DOI:10.1198/jbes.2009.06157, checked 2026-12-03). Crossref `is-referenced-by-count` returns 418 for the same DOI the same day; the gap is the usual working-paper/published split in indexing. Both recorded rather than silently picking one."
sample_period: "Not applicable — a theoretical and Monte Carlo paper. Its one empirical illustration is the US city-size distribution (Zipf's law), not a financial return series."
markets: "None. This is an estimator paper. It is admitted as the precision arithmetic behind tonight's other two notes, not as a strategy source."
tier: "A. Peer-reviewed in a leading methods journal; the central result is a proved asymptotic expansion rather than a simulation finding, with the simulations serving as confirmation; the simulation design is adversarial by construction, sweeping serial dependence (AR(1) and MA(1)), Student-t innovations with the degrees of freedom chosen from the empirical finance literature's own estimates of the tail index, and Hall-form second-order departures from an exact power law; GARCH results are reported in a technical appendix. Qualifications, both stated by the authors themselves: the asymptotic expansions are derived for independent observations and the dependent case is named as an open problem, so under dependence the simulations are the only evidence; and **the optimal choice of the number `n` of extreme observations is explicitly left for further research**, which means the single parameter this lab most wants guidance on is the one the paper does not supply."
validation_overlap: false
published_post_2018: false
read: "`www.nber.org/papers/t0342.pdf`, HTTP 200 on the first request (392 KB). `pdftotext -layout` → 122.8 KB of text, 420 instances of ` the `, no Caesar shift; the LaTeX math renders with some symbol substitution (`ζ` survives, `≠` reads as `6=`, superscripts occasionally detach) but every formula recorded below was cross-read in the prose that surrounds it. **Title-checked before parsing** per the 2026-12-02 lesson: the first 500 characters read `NBER TECHNICAL WORKING PAPER SERIES / RANK-1/2: A SIMPLE WAY TO IMPROVE THE OLS ESTIMATION OF TAIL EXPONENTS / Xavier Gabaix / Rustam Ibragimov / Technical Working Paper 342`. Read in place: the abstract; section 1 (the power-law setup, both regression forms, the bias claim, the standard-error claim and the statement of the expansion) in full; section 4 (simulation design and Tables 1 and 3 in full, read value by value); section 6 (conclusion, including the two open problems); and the Theorem 1 appendix header. Sections 2–3 (the formal expansions and the harmonic-number variants) were read for their statements rather than their proofs."
anti_lookahead_note: "There is nothing to leak. The paper contains no strategy, no portfolio, no return series and no financial sample period; its empirical illustration is a city-size distribution. Every number recorded below is a simulated estimator property under a stated data-generating process — a mean estimate, a true standard deviation, a nominal standard error — and none of them is a return, a Sharpe, an alpha or a performance figure of any kind. No date after 2011 appears in the source. Nothing in this note is post-2023."
access_note: "`www.nber.org/papers/t<number>.pdf` — the NBER **Technical** Working Paper series, which is numbered separately from the main `w` series and is the right place to look for an econometric-method paper by an NBER-affiliated author. First request, no headers, clean PDF. Worth carrying as a distinct channel from the `w` series, because a title search that fails on `w` may succeed on `t`."
---

## Why this source was admitted

Because tonight's other two notes both turn on a question neither of them answers: **how
precisely is a tail exponent known, given the number of extreme observations behind it?**

The parent object is one Hill-type exponent per month, fitted to the pooled cross-section. On
this lab's panel that is ~1,000 exceedances per month if the panel is pooled whole, and
~20–50 if it is estimated index by index or bloc by bloc — and the parent paper's own
simulations break in exactly the latter corner while the companion paper runs there anyway and
reports usable series. Deciding between those two readings is not a matter of judgement; it is
an arithmetic question about an estimator's standard error, and this is the paper that supplies
the formula in closed form.

It is admitted as a methods source under the rubric, which files estimator papers on the same
tier system as strategy papers. It is on none of the [2026-12-02] prohibited veins: it is not
about tail dependence, semibetas, synchronisation, costs, turnover, rank aggregation, multiple
testing, matching, or momentum. The pre-download detector returned **`Gabaix` 0**,
**`Ibragimov` 0**, **`Zipf` 0**, **`tail exponent` 0** over all 345 prior notes, and the single
`Hill estimator` hit was a passing mention in another note's own detector log. Unfiled.

One caution, stated up front so it is not mistaken later: **this paper is about a different
estimator from the one tonight's other notes use.** It studies the OLS log-log rank-size
regression; the parent object uses Hill's estimator. The two are alternative routes to the
same quantity, the paper compares them in passing, and the parts of it that transfer are
stated as transferring and the parts that do not are flagged.

## Mechanism

**The object.** A right-tail power law `P(Z > s) ∼ C·s^{−ζ}` with tail index `ζ > 0`. For a
left tail — which is all this lab's tail-risk family cares about — the same machinery applies
to the magnitudes of losses. Empirical work on financial series puts `ζ` in roughly `(2, 4)`,
and the paper chooses its simulation parameters from that interval on exactly that basis.

**The popular estimator and why people use it.** Order the `n` most extreme observations
`Z_(1) ≥ … ≥ Z_(n)` and run

    log(Rank − γ) = a − b · log(Size),        i.e.   log(t − γ) = a − b·log(Z_(t))

taking `b̂` as the estimate of `ζ`. With `γ = 0` this is the standard log-log rank-size
regression, justified by the approximate linear relation `log(t/N) ≈ log C − ζ·log Z_(t)`
implied by the power law. It is popular, the authors say, for its simplicity and robustness —
not because anyone thinks it is efficient. A dual form regresses log size on log shifted rank
and is shown to be equivalent in bias and standard error.

**The two defects, and this is the content of the paper.** (1) With `γ = 0` the estimator is
**strongly biased in small samples**, and the bias does not come from the tail model being
wrong — it is there for exactly Pareto, exactly independent data. (2) The **OLS standard error
is not the standard error of the tail index** and badly understates it, so taking the
regression's own inference at face value rejects the true value of `ζ` far too often.

**The fix and the correct precision, in one expansion.** Theorem 1 gives

    b̂ⁿ_γ / ζ  =  1  +  sqrt(2/n) · N(0,1)  +  (log n)² (2γ − 1) / (4n)  +  o_P((log n)²/n)

Three readings, all of them useful:

- The bias term carries the factor `(2γ − 1)`, which **vanishes at `γ = 1/2`**. Hence the
  paper's title and its one-line prescription: if you use a log-log rank regression at all,
  always regress on `log(Rank − 1/2)`, never `log(Rank)`. The shift is optimal, not a
  heuristic.
- The noise term says the estimator's **relative** standard error is `sqrt(2/n)` — it depends
  on `n`, the count of extreme observations used, and on nothing else. So the standard error of
  `ζ̂` is `sqrt(2/n)·ζ̂`, which is what should be reported.
- Both correction terms shrink in `n` only, not in the total sample size `N`. **Collecting more
  data that is not in the tail buys nothing.** That is the general form of the constraint that
  governs every construction in tonight's cluster.

## Construction recipe

**If estimating a tail exponent by OLS:**

1. Take the `n` most extreme observations in the direction of interest.
2. Regress `log(t − 1/2)` on `log(Z_(t))`, `t = 1..n`. Report the slope as `ζ̂`.
3. Report its standard error as `sqrt(2/n) · ζ̂`. **Discard the standard error the regression
   prints.**
4. Do not test a hypothesis about `ζ` with the OLS standard error under any circumstances; and
   under serial dependence, do not trust the corrected one either (see below).

**What `n` should be: the paper does not say, and says that it does not say.** The conclusion
names "the analysis of the optimal choice of the number `n` of extreme observations used in
estimation" as an open problem, together with the asymptotic bias when `n` is chosen by
minimising an asymptotic mean-squared error. This folder should therefore record that **there
is no sourced guidance on the threshold choice** beyond the two empirical conventions tonight's
other notes carry: the parent paper's fixed `q = 5`th percentile of the pooled cross-section,
and the companion paper's sweep over 3%, 4%, 6% and 7% reporting qualitatively unchanged
conclusions. A threshold swept over five values with no joint correction is weak evidence of
robustness, but it is the only evidence there is.

**The relation to the Hill estimator, stated exactly.** The paper reports, as an *unreported
preliminary* result in its conclusion, that the OLS approaches "are more robust than Hill's
estimator of a tail index under deviations from power laws". That is a soft claim by the
authors' own labelling and is recorded as such — **it is not evidence against the Hill route**,
and it should not be cited as if the paper had tested it. The classical asymptotic relative
standard error of Hill's estimator under independence is `1/sqrt(K)` on `K` exceedances
(standard extreme-value theory; **neither source read tonight states it**, and it is recorded
here as textbook background rather than as a finding of this paper). Set beside `sqrt(2/n)`,
that makes the Hill route about 1.4× more efficient per extreme observation than the corrected
OLS route — which is a reason to prefer Hill where the power law is a reasonable
approximation, and the authors' soft claim is a reason to prefer OLS where it is not.

## Robustness evidence (qualitative only)

All of the following are simulated estimator properties with the true tail index set to 1, so
a reported mean is read directly as a bias factor. Innovations are Student-`t` with 2, 3 or 4
degrees of freedom, or Hall-form second-order departures from an exact Pareto tail; dependence
is AR(1) or MA(1) in the underlying process; GARCH results sit in a technical appendix.

**The small-sample bias of the raw estimator is real and sizeable.** For exact-Pareto i.i.d.
data the uncorrected `γ = 0` estimator has mean **0.924** at `n = 50`, **0.944** at `n = 100`,
**0.961** at `n = 200` and **0.978** at `n = 500` — a downward bias of about 8% at fifty
extreme observations, decaying as `n` grows, and rejecting the true null at the 5% level in
every one of those rows. With the `γ = 1/2` shift the same rows read **1.011**, **1.001**,
**0.998**, **0.998**: the bias is gone at `n = 50`, which is the whole point.

**The standard-error understatement is the more alarming of the two defects.** In the
exact-Pareto i.i.d. row at `n = 50`, the OLS standard error averages **0.024** while the
estimator's true standard deviation across replications is **0.185** — an understatement of
roughly **eight-fold**. At `n = 500` it is 0.004 against 0.063, roughly sixteen-fold. The ratio
does not improve with sample size. By contrast the `sqrt(2/n)`-based standard error at
`γ = 1/2`, `n = 50` averages **0.202** against a true standard deviation of **0.199**, and the
match stays close across `n` — so the formula is not merely better, it is approximately right.

**Second-order departures from the power law barely matter; serial dependence matters a lot.**
Sweeping the Hall-form departure parameter `c` from 0 to 0.8 moves the estimates in the third
decimal place. Sweeping AR(1) dependence does something else entirely: at `ρ = 0.5` the mean
estimate rises to about **1.13** and at `ρ = 0.8` to about **1.26–1.49** depending on `n`, the
bias **persisting at `n = 500`**, and the true standard deviation inflating by two to three
times relative to the independent case — at which point even the corrected standard error
understates it and the true null starts being rejected again. MA(1) dependence is far more
benign than AR(1). The honest summary is the authors' own: the expansions are proved for
independent data, the dependent case is an open problem, and block-bootstrap is suggested as
the route to it.

**One contrast that must not be blurred.** The dependence that damages the estimator here is
**serial** dependence in the sampled process. The dependence the parent object's own appendix
tests is **cross-sectional** factor dependence among contemporaneous returns, and it finds the
Hill estimator little affected by it — for a reason specific to that case (a common additive
factor shifts the distribution and finding a fixed quantile re-centres it). These are two
different robustness claims about two different estimators under two different dependence
structures. **Neither licenses the other**, and a candidate built on a pooled monthly exponent
inherits both questions: the cross-sectional one, which the parent answers, and the serial one
— the panel's daily returns pooled within a month *are* serially dependent, in volatility if
not in level — which **nothing in this folder answers**.

## Implementability here

**The arithmetic the cluster needed, now closed-form.** Relative precision of a tail exponent
is set by the count of tail observations:

| what is pooled per month | approximate exceedances at `q = 5` | relative s.e., Hill `1/sqrt(K)` | relative s.e., corrected OLS `sqrt(2/n)` |
|---|---|---|---|
| whole eligible panel (~1,000 names × ~21 days) | ~1,050 | ~3% | ~4% |
| one large index (~500 names × ~21 days) | ~525 | ~4% | ~6% |
| one bloc of mid-size indices (~150 names) | ~160 | ~8% | ~11% |
| one small index (20–50 names) | ~21–53 | ~14–22% | ~19–31% |

(Exceedance counts are arithmetic from the panel's shape and the parent object's `q = 5` rule,
not a measurement of lab data; the two formulas are as sourced above, the Hill one as textbook
background.) **This settles the open question in tonight's cluster.** A pooled monthly exponent
on this panel is a precisely measured quantity. A per-small-index one carries a relative
measurement error of a fifth to a third, against a state variable whose month-to-month
*signal* is what a loading regression is trying to read — and on top of that it sits in the
parent paper's simulated bias corner. **The two constructions are not variants of one idea;
one is estimable and one is mostly noise.**

**A triangulation that supports the arithmetic, and it is the folder's inference, not any
source's.** The parent paper reports a monthly AR(1) of about 0.93 for a tail series estimated
from the whole of a large national market; the companion paper reports per-country AR(1)
coefficients "typically exceeding 0.50" for the identical estimator run on cross-sections one
to two orders of magnitude thinner. If the latent state is similarly persistent everywhere,
that drop is what added measurement error does to a measured autocorrelation — which is the
same mechanism the parent paper invokes when it argues its own 0.93 is biased downward by
estimation noise. **Three independent sources therefore line up on one practical conclusion:
pool wide, and treat a thin-panel exponent as a noisy proxy rather than a different signal.**

**Where this bites beyond tail risk, and this is the transferable part.** The `sqrt(2/n)` rule
and the `(log n)²/(4n)` bias term are about *any* quantity this lab estimates from the extreme
observations of a panel — a per-name tail index, a Value-at-Risk slope, an Amihud-style
regression fitted on the worst days, a crash-probability score. Three standing consequences,
filed as `#567`:

1. **Count the tail observations, not the data.** A score computed from the worst 1% of a
   name's own daily history over one year has ~2–3 observations behind it. Its relative
   standard error is then of order one. No amount of cross-sectional breadth repairs a
   per-name statistic estimated from three points; it only averages the noise down at the
   *portfolio* level, which is a different claim from the score being informative per name.
2. **A regression's own standard error is the wrong one for a tail parameter**, by close to an
   order of magnitude in this paper's simulations. Any pre-trial screen of the form "the
   loading is significant" on a tail-fitted quantity is therefore not a screen at all unless
   the standard error was replaced.
3. **If a log-log rank regression is ever written here, it uses `Rank − 1/2`.** It is a
   one-character change with a proved optimality property and no cost.

**What this note does not license.** It is not a strategy source and contains no candidate. It
does not establish that the Hill route is better or worse than the OLS route — the paper's own
comparison is explicitly preliminary and unreported. It says nothing about whether a tail state
is priced, in any market. And it leaves the threshold choice open, so the `q = 5` convention
this cluster inherits remains a convention.

## Related

- `2026-12-03-aggregate-tail-risk-from-the-cross-section-of-returns.md` — the object whose
  precision this note computes. Its appendix is the complementary robustness result:
  cross-sectional factor dependence barely affects the Hill estimate, and its bias corner is
  at roughly 25 exceedances, which the table above locates exactly.
- `2026-12-03-international-tail-risk-and-the-country-cross-section.md` — the source that runs
  the estimator in that corner across 48 markets. Read together with the table above: its
  thin-country series are *estimable*, which it demonstrates, and *imprecise*, which this note
  quantifies. Both are true and the folder should carry both.
- `2026-12-02-tail-beta-evt-estimation-and-the-absent-premium.md` — the folder's other
  source that lives on the `k` worst observations only, and whose own central difficulty is the
  same one: how few observations a tail is actually estimated from.
- `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` — the other
  note in this folder touching power-law tails, and the one that establishes how nearly free a
  Gaussian null is to beat on a joint-tail claim.
