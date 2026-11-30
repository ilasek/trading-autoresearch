---
title: "Synchronizing Multivariate Financial Time Series"
authors: Audrino, Bühlmann
year: 2004 (ETH Seminar für Statistik Research Report No. 97, May 2001)
venue: The Journal of Risk 6(2) — Tier 2 (peer-reviewed, but a specialist risk-management journal with a modest citation base; the parent idea's venue, Journal of Derivatives, is Tier 3 practitioner-academic)
url: https://doi.org/10.21314/jor.2004.105 — read in full from the ETH Research Collection working-paper version, https://doi.org/10.3929/ethz-a-004218120
citations: 14 (Crossref `is-referenced-by-count`, DOI:10.21314/jor.2004.105, checked 2026-11-30). Semantic Scholar returns *not found* for the same DOI; OpenAlex not consulted (budget reserved). The parent source it generalises — Burns, Engle & Mezrich 1998, *Journal of Derivatives* 5(4), DOI:10.3905/jod.1998.408000 — carries **97** (Crossref, checked 2026-11-30), so the *method* is far better cited than this paper is.
sample_period: 1990-01-17 to 1994-06-22 (1000 common trading days)
markets: Seven national index series — US (DJIA), France (CAC 40), Germany (DAX), Italy (BCI General), Netherlands (CBS All-Share), UK (FT-SE-A All-Share), Japan (Nikkei 225)
tier: B
validation_overlap: false
published_post_2018: false
---

Read **in full** (135 KB of clean text from `pdftotext -layout`, 280 instances of `" the "`,
no shift or dropout). This is the methods paper behind the one-line "synchronize with Burns et
al. (1998)" that a dozen later papers cite without restating; the ETH working-paper version
carries the derivation, the estimated transform matrix and the empirical correlation tables.

**Why this note exists.** The [2026-11-29] primary aim asked for a source on the
non-synchronous close as it affects a cross-sectional statistic, admissible only if it
(i) concerns a statistic computed from **same-dated** closes across markets in different
sessions, (ii) states the bias's **direction or structure**, (iii) offers a correction
computable from **daily closes alone**, and (iv) reports evidence across more than one region.
This source satisfies all four. It does **not** satisfy the aim's harder clause — it says
nothing quantified about a *signed or conditional* statistic (see Robustness evidence).

**A correction to the folder's own audit, stated first because it changes what tonight was
for.** The [2026-11-29] entry says the folder "holds non-synchronous trading as eleven
passing mentions and no dedicated note". That is **wrong**:
`notes/2026-09-08-nonsynchronous-trading-econometrics.md` is a dedicated, read-in-full note on
Lo–MacKinlay (1990, *Journal of Econometrics*), with both propositions, the time-aggregation
result and a derived attenuation corollary. The real gap was narrower and this note fills it:
Lo–MacKinlay model non-trading as **i.i.d. Bernoulli censoring** and their own note says so
explicitly — *"a systematic time-zone offset is a deterministic lag, and the model does not
claim to cover it."* This paper is about exactly that deterministic lag.

## Mechanism

A daily panel of closes across time zones is not a panel of simultaneous prices. Information
keeps arriving while a market is shut. The authors' framing: *"the value of real global
portfolios constructed on daily data across different markets is never known at a fixed point
in time."* Their worked case is the lab's case verbatim — if the US market falls 1% after
London closes, the London close of that date does not contain it, so *"the US share of the
portfolio declines today while the London share declines tomorrow."*

The structure is a **deterministic per-market offset**, not a random censoring. Observed prices
are `S_{t_j, j}` with `t_j = k − c_j`, `0 ≤ c_j ≤ 1`, where `c_j` is market `j`'s offset in days
behind the chosen synchronization instant and `c_1 = 0` for the anchor market. Everything
follows from that one vector of offsets.

**Direction of the bias on a contemporaneous second moment.** Same-dated correlations are
attenuated, and the attenuation scales with the session gap, not with liquidity. The authors'
own statement: *"The empirical correlations are typically too small for highly asynchronous
markets."* On their seven indices the US–Japan pair — the largest gap in the set — is the
extreme case, with the measured same-dated correlation **roughly half** its synchronized value,
while pairs inside continental Europe move far less. Note the **sign** of the dependence on the
offset *difference*: this is the same functional shape the folder already derived from
Lo–MacKinlay's (2.24)/(2.27) — attenuation depends on the *difference* of the two series'
staleness and vanishes when they share it — reached here from a deterministic rather than a
stochastic model. **Two independent derivations now agree on the shape.**

The authors also give the honest converse, which matters more than the headline:
*"there is no reason to believe that synchronization generally yields higher correlations"*, and
*"some of the strong correlations in synchronized data are due to the simple model for the
synchronization transform."* The correction can over-correct, and its over-correction is a
property of the model fitted for it, not of the data.

## Construction recipe

Define the synchronized log price as a conditional expectation at a **single common instant**
chosen once (they use the last-closing market, 16:00 New York; a European or Asian anchor is
equally admissible and changes which row of the transform is zero):

    log S^s_{t,j} = E[ log S_{t,j} | F_t ],    F_t = { S_{t_j,j} : t_j ≤ t, all j }

For the anchor market the conditional expectation **is** the observed close, so its row of the
transform is identically zero. For a market that closed before the anchor instant, its own past
and every other market's are informative about where it would have been.

The implementable step is three lines.

1. **Fit an auxiliary VAR(1)** on the raw (asynchronous) daily return panel:
   `X_t = A · X_{t-1} + ε_t`. They fit `A` by **Yule–Walker** first, then sparsify
   (set `A_ij = 0` where its t-ratio fails), then re-estimate the surviving entries by MLE in
   the same model. The Gaussian-homoscedastic assumption is acknowledged as unrealistic and is
   used only to *select the structure* of `A`.
2. **Transform the returns**:

        X^s_t = X_t + A · ( X_t − X_{t-1} )                                    (their eq. 2.6)

   If `A = 0` the data were already synchronous. The anchor market's row being zero means its
   returns pass through unchanged.
3. **Fit whatever multivariate model you wanted** on `X^s` rather than `X`. They use
   CCC-GARCH(1,1) and call the result the *synchronous* CCC-GARCH; the synchronization is a
   pre-processing step, not a new estimator.

**Read the algebra of step 2, because it is the useful export.** The leading term of
`A · (X_t − X_{t-1})` for a non-anchor market `j` is
`A_{j,anchor} · X_{t,anchor} − A_{j,anchor} · X_{t-1,anchor}`: it **adds the anchor market's
same-dated move** (which landed after `j` closed) and **subtracts the anchor's previous-day
move** (which `j`'s close already absorbed). The first half alone is the one-beta projection of
`notes/2026-11-30-stale-closes-and-the-one-beta-fair-value-correction.md`; the second half is
the de-double-counting term that correction omits. **This paper is that correction's matrix
generalisation with the differencing term restored.**

**Shape of the fitted transform, as structure rather than as a number.** In their estimate the
column belonging to the last-closing market carries by far the largest coefficients and is
populated for *every* other market, which they call *"natural since the exchange in New York
closes last"*. Every other column is near-empty after sparsification, except a small and
*negative* set of coefficients on the first-closing market. So the practical content of the
whole matrix is: **one dense column for the market that closes last, and almost nothing else.**
That is what makes the one-beta special case a reasonable approximation and what tells you which
single regressor to use if you only get one.

## Robustness evidence (qualitative only)

- **Multi-market by construction**: seven national indices spanning three session blocks (Asia,
  Europe, North America), which is the same session geometry as this repo's nine tracked
  indices.
- **Low citation count, specialist venue, single sample.** Tier B and not more. The parent idea
  (Burns–Engle–Mezrich) is the well-cited object; this is its careful write-up.
- **The method is algebra, not an anomaly**, so decay does not apply: `X^s_t = X_t + A(X_t −
  X_{t-1})` is an identity given the AR(1) and the definition of the synchronized price. What
  can fail is the AR(1) itself and the sparsification.
- **No quantified claim about a signed or conditional statistic.** They do carry the question to
  a *tail* object — VaR and expected shortfall — and conclude only, from figures and a
  descriptive residual boxplot rather than a test, that synchronized multivariate estimates are
  "more progressive" (less conservative) and fluctuate more, and that the better in-sample fit
  argues this is the right behaviour. **Direction unstated, magnitude unmeasured.** Record this
  as the aim's negative half: the literature synchronizes an *unconditional* covariance and then
  hands the synchronized series to a tail model; nobody here prices what the offset does to the
  tail statistic itself.
- Backtesting a tail statistic is called *"generally very difficult"* by the authors, which is
  why the claim stays descriptive.

## Implementability here

**This is a measurement tool, not a strategy.** Three uses, in order of value.

**1. It is the missing instrument for `#546`(c) — and it is cheap and causal.** The open
question asks whether the signed-covariation split survives the fact that a market-wide co-jump
lands on different dated bars in Tokyo, Hong Kong, Europe and the US. The recipe above builds a
session-aligned price panel from closes alone. Two cautions specific to this lab:
  - **Fit `A` walk-forward.** A single full-sample Yule–Walker fit applied backwards is exactly
    the lookahead `causality_check` is built to catch. `strategies/lib/walkforward.py` is the
    bookkeeping. For a *diagnostic* computed on the train split this matters less, but any
    candidate that uses synchronized returns inside `generate_weights` must refit.
  - **The transform is compatible with protocol v3's fill rule, and this is worth stating
    plainly.** `A · X_t` uses the *same row's* US close, which sits ~15 hours after Tokyo's close
    of that date. That is not a peek, because v3 fills a row emitted on `d` at each name's first
    *real* close after `d` — for a Tokyo name, Tokyo's close on `d+1`, by which time the US close
    of `d` is in the past. A synchronized signal on row `d` is causal under v3 in a way it would
    not have been under a same-close convention.
  - **Sparsify, do not estimate a full matrix.** At ~1,400 names a free `A` is hopeless; the
    paper's own finding is that one column does the work. The lab's version should be
    **one coefficient per name on a same-dated US (or last-closing) proxy**, estimated on a
    trailing window, with the `X_{t-1}` term kept.

**2. It prices a bias in numbers the lab prints, in the direction the lab already measured.**
`learnings.md` [2026-09-24] records that recomputing `E/Var` from overlapping 3-day returns
raises it in **all 15 regions** (mean +0.030, largest in HK/AU/DK/NL/UK, US second-smallest) and
that the effect is **invisible in the cross-sectional rank**. This paper says why the regional
ordering came out that way — the attenuation tracks the session gap to the anchor — and supplies
a correction that does not require giving up daily sampling. The standing rule is unchanged:
**a level is biased, a rank is not**; this adds that the level's bias is estimable rather than
merely bounded.

**3. A caution the lab should carry before using this to "fix" anything.** Synchronization
replaces a known attenuation with an estimated transform, and the authors say the transform's
own error shows up as *inflated* correlations. For the lab's purposes — paired standard errors,
blend `rho`, decorrelation screens — an attenuated `rho` is **conservative** (it inflates the
paired SE and raises the required-gain bar), whereas an over-corrected `rho` is **permissive**.
Prefer the biased-but-conservative raw number for any gate, and use the synchronized number only
as a diagnostic, unless the measurement below says the correction is small.

**Free measurement this note owes the lab (no trial, no returns scored).** Fit one
coefficient per region on the same-dated US proxy return over the train split, build the
synchronized panel by `X^s = X + A(X − X_{-1})`, and report, per region: (a) the mean pairwise
same-dated correlation before and after, (b) the change in the **cross-sectional rank**
correlation of any score the lab actually uses, and (c) whether the per-region coefficient is
monotone in the session offset. (a) tests the level claim, (b) re-tests the standing
rank-invariance rule under a *deterministic*-offset correction rather than under temporal
aggregation, and (c) is the falsification: if the fitted coefficients do not order by time zone,
the transform is fitting something else.

## Related

- `notes/2026-09-08-nonsynchronous-trading-econometrics.md` — Lo–MacKinlay (1990). The
  **stochastic-censoring** half of the same problem, with closed-form second moments, the
  portfolio sign flip, the overidentifying restrictions and the `1/q` aggregation rate. That
  note explicitly disclaims the deterministic time-zone offset; this note covers it. Read the
  two together: Lo–MacKinlay say *how big an i.i.d.-censoring artifact can be* (small, for
  liquid single-country data), this says *how to remove a deterministic session offset*.
- `notes/2026-11-30-stale-closes-and-the-one-beta-fair-value-correction.md` — the same
  correction in its one-regressor form, with multi-region evidence on how large the stale
  component is and the sign-conditioned test that it removes.
- `notes/2026-11-30-exceedance-correlation-and-the-conditioning-bias.md` — the signed
  conditional statistic this paper does *not* price, plus the horizon-invariance diagnostic that
  separates the two.
- `notes/2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` — the object
  `#546`(c) is about.
- `notes/2026-09-07-hierarchical-risk-parity-clustering-allocation.md` — the "build the distance
  matrix on weekly returns" rider. Synchronization is the alternative to that aggregation, at
  the cost of an estimated transform.
