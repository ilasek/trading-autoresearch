---
title: "t-Statistic Based Correlation and Heterogeneity Robust Inference"
authors: Ibragimov, Müller
year: 2010
venue: Journal of Business & Economic Statistics 28(4), 453–468 (venue tier 1 — an ASA flagship methods journal)
url: https://doi.org/10.1198/jbes.2009.08046 — read in full from the deposit at Imperial College London's Spiral repository (https://spiral.imperial.ac.uk/bitstreams/4f8594b9-d979-46d4-8ac3-d20bcbeafe35/download, HTTP 200, 686 KB, 45 pages), whose file is the Harvard Institute of Economic Research Discussion Paper 2129 (February 2007) / SSRN 964224 working-paper version; `pdftotext -layout` → 115 KB of text, 497 lines containing `" the "`, `( )`-dropout check zero, no ASCII shift, title line read before parsing and verified
citations: 237 (Crossref `is-referenced-by-count`, checked 2026-12-04); 333 (Semantic Scholar, checked 2026-12-04)
sample_period: theorems and Monte Carlo throughout (10,000 replications per cell). The panel designs are Thompson's published data-generating processes at `N = 10, T = 50` and `N = 50, T = 25`; the time-series designs use α-stable disturbances. There is no empirical application and no market data anywhere in the paper; no part of the sample touches 2018–2023
markets: none
tier: A
validation_overlap: false
published_post_2018: false
---

## Access

The folder's co-author-institution procedure, run as a **list** per the [2026-12-03] lesson:
Princeton hosts only slide decks for this paper, and the LMU-hosted path a search result named
404'd, but the second author's *other* institution's repository served the full working paper on
one request. The published JBES version was not attempted. **Caveat stated once: section,
theorem and table numbers below are the working paper's.** The theorems below are attributed in
the paper to Bakirov–Székely (2005), which was not read; the authors state they had
independently proved the `α ≤ 0.05` case.

## Mechanism

This is the **third** route to dependence-robust inference on a pooled panel, and it is the only
one of the three that needs **no variance estimator, no bandwidth and no block length**. It is
also the one that, read correctly, tells this lab what its most-used inference construction
(Fama–MacBeth-style averaging across dates) is and is not licensed to do.

**The construction in one sentence.** Partition the data into `q ≥ 2` groups; estimate the
scalar parameter of interest separately within each group to get `β̂₁, …, β̂_q`; run the
**ordinary one-sample `t`-test on those `q` numbers**, with `q − 1` degrees of freedom. That is
the whole method.

**Why it is valid, and this is the part that is surprising.** It rests on a small-sample result
about the textbook `t`-test: for independent Gaussian observations with **unequal** variances,
the usual `t`-test is still **conservative** — provided the level is low enough. Precisely
(their Theorem 1, from Bakirov–Székely 2005): if `α ≤ 2Φ(−√3) = 0.08326…`, then for **all
`q ≥ 2`**,

> `sup over {σ²₁,…,σ²_q} of P(|t| > cv_q(α) | H₀) = P(|T_{q−1}| > cv_q(α)) = α`

i.e. the worst case over all variance heterogeneity is exactly the nominal level. The
worst-case configuration is identified: `σ²₁ = ⋯ = σ²_k` and `σ²_{k+1} = ⋯ = σ²_q = 0` for some
`k` — some groups carry all the information and the rest are degenerate.

**The level ceiling is sharp and is a usable rule.** The 8.33% bound is not slack. For a
**two-sided 10% test** the guarantee holds only for `q ≤ 14`; at `q ≥ 15` the worst case is
`k = 14` and the ordinary 10% `t`-test is **no longer automatically conservative**. By symmetry
the same applies to a **one-sided 5%** test. The paper's focus, and the safe operating region,
is **two-sided tests at 5% or lower**, where it holds for every `q ≥ 2`. The authors also give
adjusted critical values `c̃v_q(α)` for the 10% and 20% cases.

**What the method buys and what it costs.** The knowledge about the dependence structure is
pushed entirely into one assumption — that the `q` **group estimators** are approximately
independent, unbiased and Gaussian — and nothing is assumed about dependence *inside* a group.
Compare the alternatives: consistent variance estimators (White, Newey–West/Andrews,
Rogers/Arellano clustering, Conley's spatial estimators) all *"derive their asymptotic validity
from averaging over an infinite number of essentially uncorrelated"* units — and, the paper
notes in a footnote, **so do block bootstrap and subsampling**. When *"correlations are
pervasive and pronounced enough"*, that averaging is unavailable and all of them degrade
together. A further optimality claim (Theorem 2): in the equal-variance benchmark the 5%
two-sided `t`-test is the **uniformly most powerful scale-invariant** test, so the procedure is
not merely valid but efficient against that benchmark.

**The price, in closed form, and it is the robustness–efficiency trade-off made numerical.**
Against an infeasible test that knew the variance, the largest loss of local asymptotic power is

> **≈32 percentage points at `q = 4`, ≈13 at `q = 8`, ≈5.8 at `q = 16`** (5% two-sided,
> equal-variance benchmark, which is the worst case for the method).

So *"as soon as `q` is moderately large (say, `q = 16`) there exist only modest gains in terms
of local asymptotic power (less than 6 percentage points for 5% level tests) of efforts to
consistently estimate the asymptotic variance"*. Fewer groups means weaker independence
assumptions and sharply less power; the trade-off is monotone and the numbers above are the
exchange rate.

**The result that reframes an instrument this lab already uses.** *"If one is willing to assume
that there is no time series correlation … then our approach with time periods as groups becomes
the so-called Fama–MacBeth approach."* So: **cross-sectional-regression-then-t-test-the-slopes
is the `q = T` special case of this method**, and the paper *"formally justif[ies] this approach
for `T` small and possible heterogeneity in the variances of `β̂_j`"` — including stochastic,
persistently dependent variances, *"which would typically arise when regression errors follow a
stochastic volatility model with some common volatility component."* The flip side is the
constraint: the justification is **conditional on no time-series correlation in the per-date
estimates**. If that fails, the repair is **fewer, coarser groups**.

## Construction recipe

1. **Choose the grouping axis from what you are willing to assume is independent**, not from
   what is convenient. The paper's menu: (a) **consecutive time blocks**, when dependence is
   assumed to decay with time distance; (b) **individuals**, when the units are independent of
   each other but serially dependent (`q = N`); (c) **clusters by an exogenous grouping**
   (industries, in their finance example, following Froot 1989); (d) **both at once**, e.g.
   *"forming twice as many groups as there are industries by splitting each industry group into
   two depending on whether `t < T/2`"*.
2. **For the time-block case, the groups are equal-length and contiguous**:
   `G_j = {t : (j−1)T/q < t ≤ jT/q}`. *"The smaller `q`, the less approximate independence in
   time is imposed."* The paper's worked sizing: with `T = 24` annual observations, *"one might
   form 8 groups of 3 year blocks, or, more conservatively, 4 groups of 6 year blocks."*
3. **Estimate the parameter within each group** by whatever estimator is appropriate — OLS, IV,
   GMM or a nonlinear model; the asymptotics are given for exactly identified GMM, so the method
   is **not** restricted to linear regression. The parameter must be **identified within each
   group**; a regressor that varies only across groups cannot be, and the fix is to put more
   than one group's worth of data in each group.
4. **Test**: `t = √q · β̄ / s_β` where `β̄` and `s_β` are the ordinary mean and sample standard
   deviation of `β̂₁, …, β̂_q`; compare to the `t_{q−1}` critical value. **Two-sided, at 5% or
   lower.** A confidence interval of level `C ≥ 95%` built from the same formula has effective
   coverage of at least `C`.
5. **Do not weight the groups by estimated precision.** The paper considers the
   inverse-variance-weighted alternative `t̃` and notes no small-sample optimality claim can be
   made for it, and that *"a test based on `t̃` can have low power even for very distant
   alternatives"* when the variances are too heterogeneous.

**Bonus: a free diagnostic of whether the lab's own standard errors are consistent.** Section
3.4. If the assumptions needed for a consistent variance estimator hold, then they also permit
consistent per-group estimates `σ̂²_j`, and the standardised group estimates satisfy
`√n β̂_j/σ̂_j = √n β/σ̂_j + ε_j` with `ε_j` i.i.d. `N(0,1)`. Therefore

> **`Σ_{j=1..q} ε̂²_j` is approximately `χ²_{q−1}`, and a value in its upper tail means the
> `σ̂²_j` are systematically too small** — *"say because of some ignored positive correlation in
> the data"*. *"If such a test rejects, one might abandon the attempt of consistently estimating
> `σ²` and instead rely on the `t`-statistic approach."*

This is a specification test **of a standard error**, which is an object the folder has never
had a test for.

## Robustness evidence (qualitative only)

Theorems plus Monte Carlo across four data types (time series, panel, clustered, spatial); no
replication literature, and the key small-sample theorem is attributed rather than reproved.
The paper is unusually explicit about where its method loses.

1. **Size control in the panel designs is good and the comparisons are unflattering to the
   defaults.** In a panel where the units are independent but serially dependent, grouping by
   unit holds size essentially at nominal across the whole serial-correlation grid, while
   clustered standard errors (with and without fixed effects) drift above nominal as serial
   correlation rises and drift furthest under heteroskedasticity. In the harder designs with
   dependence in **both** dimensions, the group `t`-statistic keeps reasonable size up to strong
   persistence, **both** Fama–MacBeth corrections (Newey–West, and the Fama–French `(1+ρ̂)/(1−ρ̂)`
   inflation) over-reject substantially at every persistence level including zero, and
   **two-dimensional clustering over-rejects severely under a common persistent factor**.
2. **The size advantage is paid for in size-adjusted power, and the paper says so**: *"these
   advantages in size control of the `t`-statistic approach come at a certain cost in size
   adjusted power, though, especially for `q` small"*, with the Fama–MacBeth variants more
   powerful when persistence is low. Size-adjusted power rises steeply in `q` across the panel
   tables. **This is the source's engagement with admission criterion (iii), and it is honest in
   the unfavourable direction.**
3. **Breaking down is predictable and is located.** Size deteriorates when persistence is
   extreme, and the conclusion names the general condition: *"As long as there are no pronounced
   common shocks and the group sizes are not too small, the normality assumption seems rather
   weak"* — i.e. **pronounced common shocks are the failure mode**, which is exactly the regime
   the first note tonight shows is an equity panel's.
4. **Robust to fat tails where a competing method is not.** In time-series location models with
   α-stable disturbances the group `t`-statistic holds near-nominal size at small `q` while a
   subsampled `t`-statistic's size rises badly with the number of subsamples.
5. **Where the method loses outright**: in the spatial designs, size-corrected power is *always*
   below that of nonparametric spatially-consistent variance estimators at small bandwidth. The
   method is a size-control instrument, not a power instrument.
6. **The authors state the judgment problem as a problem**: *"in applications it will be a
   challenge to decide on the number and composition of groups"*, with the defence that other
   methods make the same assumption **implicitly** — their example being that one can have a
   substantive argument about whether 8-year block averages are independent but *"much more
   difficult to have a substantive debate about the appropriateness of, say, Andrews' (1991)
   consistent long-run variance estimator"*. That argument is the best reason to prefer this
   route here, and it is an argument, not evidence.

## Implementability here

**What this is for.** Any statement the lab makes as a `t` on a pooled or averaged panel
quantity, where the dependence is in both axes and the lab does not want to model it. It needs
**nothing**: no new data, no bandwidth, no block length, no resampling, no trial. It is a
rearrangement of numbers the lab already computes.

**Three concrete uses, in descending order of value.**

1. **Re-state the lab's pooled `t`-statistics as group `t`-statistics on contiguous date
   blocks.** `experiments/learnings.md` is full of pooled ICs and pooled slopes quoted with a
   `t`. Split the estimation window into `q` contiguous blocks, re-estimate the same quantity
   inside each, and `t`-test the `q` values at 5% two-sided. Sizing for this repo: validation is
   **six years / ~72 month-ends**, so `q = 4` (18-month blocks) or `q = 6` (annual blocks) are
   the honest choices and `q = 8` is about the ceiling before the blocks stop being plausibly
   independent at monthly rebalance horizons. **At `q = 4` expect to lose up to ~32 points of
   power** relative to an idealised test — meaning this instrument will *fail to confirm* many
   results the pooled `t` confirmed, and the paper's own tables say that is mostly the pooled
   `t`'s size problem rather than this test's weakness. That asymmetry is the point of running
   it.
2. **Run the `χ²_{q−1}` diagnostic on the lab's own standard errors.** The lab has several
   standard-error constructions in use (the paired stationary block bootstrap, the
   construction non-standard error, pooled OLS `t`s). Section 3.4's test asks directly whether a
   per-group version of such an estimator is consistent, and rejection is evidence the lab's
   quoted errors are **too small**. This is the cheapest item in tonight's set and it is a test
   of the lab's measurement apparatus rather than of a strategy.
3. **It licenses, and bounds, the Fama–MacBeth construction.** The lab's per-date
   cross-sectional IC / slope averaged over dates **is** this method with `q = T`. The licence:
   it is valid with heterogeneous and even stochastically dependent per-date variances, and does
   not need `T` large. The bound: the licence is conditional on **no serial correlation in the
   per-date estimates**, and the paper's own simulations show the usual repairs for that
   (Newey–West on the slope series, the `(1+ρ̂)/(1−ρ̂)` inflation) **over-reject even at zero
   persistence**. So: measure the autocorrelation of the per-date slope series, and if it is not
   negligible, **drop to contiguous blocks rather than patching the Fama–MacBeth standard
   error**. For monthly-rebalance signals with persistent scores — which is most of what the lab
   builds — non-negligible is the expected case.

**Known pitfalls, in the order they will bite.**

1. **Pronounced common shocks violate the group-independence assumption on the time axis.** A
   market factor is common to all names *within* a date, which is harmless (it is inside the
   group when groups are date blocks), but a persistent common factor makes adjacent *blocks*
   dependent. The lower `q`, the weaker the assumption — prefer `q = 4` over `q = 8` when the
   score is slow-moving.
2. **5% two-sided or lower, and nothing else.** A 10% two-sided or 5% one-sided claim at `q ≥ 15`
   has no guarantee. The lab should not quote a one-sided group-`t` result.
3. **Each group must identify the parameter.** A region- or market-level contrast cannot be
   estimated from one region; group by date blocks in that case, or put several regions per
   group.
4. **Do not precision-weight the groups**, per step 5.
5. **Low power is the cost, not a bug, and a null here is weak evidence of absence.** At `q = 4`
   this test will not detect effects the lab considers real. Report it as a *robustness* check
   that a claim survives, never as a refutation when it does not.
6. **Not a replacement for the Sharpe-difference test.** The promotion statistic is a paired
   Sharpe difference on one return series; that remains
   `notes/2026-08-24-testing-differences-of-sharpe-ratios.md`'s object. A group-`t` version of
   it — six annual skill differences, `t`-tested — is a *different and much weaker* statistic
   than the paired bootstrap, and the lab should not swap one for the other without saying which
   it is quoting.

## Related

- `notes/2026-12-04-panel-moving-blocks-bootstrap-and-the-rate-collapse.md` — the resampling
  route, and the source of the `√T` effective-sample-size result that explains *why* a
  group-`t` on `q` date blocks is not as wasteful as it looks: under a common factor the dates
  were the sample all along.
- `notes/2026-12-04-wild-cluster-bootstrap-and-the-few-cluster-floor.md` — the grouped
  resampling route. This source's panel simulations find the group-`t` better-sized than
  two-dimensional clustering at small panel dimensions, which is a direct and adverse comment
  on that literature's two-way estimator; the two notes disagree about what to do at small `G`
  and the disagreement is carried open.
- `notes/2026-11-17-which-dependence-structure-licenses-which-standard-error.md` — Petersen's
  survey of exactly the finance standard-error corrections this source benchmarks against, and
  which it cites.
- `notes/2026-11-19-dependence-robust-inference-on-a-set-of-estimates.md` — the adjacent object
  (inference on a *set* of estimates with dependence), where the groups are studies rather than
  date blocks.
- `notes/2026-12-03-estimating-a-tail-exponent-bias-and-the-standard-error.md` — the
  Gabaix–Ibragimov open problem that aimed this session. The same first author; this method is
  the dependence-robust *inference* route and does **not** correct the tail index's own AR(1)
  bias, which stays open.
